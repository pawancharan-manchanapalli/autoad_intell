
"""
AutoAd Intelligence - Data Transformation

Features:
- Automated data quality validation
- Batch-level deduplication
- Structured logging
- Error handling
- Idempotent S3 output naming
- Dry-run testing
"""

import argparse
import boto3
import pandas as pd
import json
import hashlib
import logging

from io import BytesIO
from pathlib import Path
from batch_report import generate_batch_report

# ==========================================================
# AWS CONFIGURATION
# ==========================================================

s3 = boto3.client("s3", region_name="ap-south-1")
bucket = "autoadbmw"

# ==========================================================
# LOGGING CONFIGURATION
# ==========================================================

log_dir = Path(__file__).resolve().parent / "logs"
log_dir.mkdir(exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(log_dir / "pipeline.log"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

# ==========================================================
# COMMAND-LINE ARGUMENTS
# ==========================================================

parser = argparse.ArgumentParser()

parser.add_argument("s3_key")

parser.add_argument(
    "--dry-run",
    action="store_true"
)

args = parser.parse_args()
s3_key = args.s3_key

try:

    # ======================================================
    # 1. READ RAW JSON FROM S3
    # ======================================================

    logger.info("Processing raw file: %s", s3_key)

    response = s3.get_object(
        Bucket=bucket,
        Key=s3_key
    )

    ads = json.loads(response["Body"].read())

    if not isinstance(ads, list) or not ads:
        raise ValueError("Empty or invalid dataset")

    if not all(isinstance(ad, dict) for ad in ads):
        raise ValueError("Invalid advertisement records")

    input_count = len(ads)

    logger.info("Input records: %s", input_count)

    # ======================================================
    # 2. SELECT REQUIRED COLUMNS
    # ======================================================

    columns = [
        "adArchiveId",
        "pageName",
        "adText",
        "headline",
        "format",
        "platforms",
        "isActive",
        "daysActive",
        "startedAt",
        "lastShownAt",
        "landingUrl",
        "ctaText",
        "scrapedAt"
    ]

    df = pd.DataFrame(ads).reindex(columns=columns)

    # ======================================================
    # 3. STANDARDIZE COLUMN NAMES
    # ======================================================

    df.columns = (
        df.columns
        .str.replace(
            r"([a-z0-9])([A-Z])",
            r"\1_\2",
            regex=True
        )
        .str.lower()
    )

    # ======================================================
    # 4. CONVERT DATA TYPES
    # ======================================================

    df["ad_archive_id"] = (
        df["ad_archive_id"]
        .astype("string")
        .str.strip()
    )

    for column in [
        "started_at",
        "last_shown_at",
        "scraped_at"
    ]:
        df[column] = pd.to_datetime(
            df[column],
            errors="coerce",
            utc=True
        )

    original_duration = df["days_active"].copy()

    df["days_active"] = pd.to_numeric(
        df["days_active"],
        errors="coerce"
    )

    df["is_active"] = (
        df["is_active"]
        .astype("string")
        .str.strip()
        .str.lower()
        .map({
            "true": True,
            "false": False
        })
        .astype("boolean")
    )

    # ======================================================
    # 5. DATA QUALITY VALIDATION
    # ======================================================

    quality = {

        "input_records": input_count,

        "missing_ids": int(
            (
                df["ad_archive_id"].isna()
                | df["ad_archive_id"].eq("")
            ).sum()
        ),

        "missing_scrape_timestamps": int(
            df["scraped_at"].isna().sum()
        ),

        "invalid_durations": int(
            (
                df["days_active"].lt(0)
                | df["days_active"].isin(
                    [float("inf"), float("-inf")]
                )
                | (
                    original_duration.notna()
                    & df["days_active"].isna()
                )
            ).sum()
        ),

        "missing_or_invalid_status": int(
            df["is_active"].isna().sum()
        )
    }

    logger.info(
        "DATA_QUALITY | %s",
        json.dumps(quality)
    )

    errors = sum(
        value
        for key, value in quality.items()
        if key != "input_records"
    )

    if errors > 0:
        raise ValueError(
            "Data quality validation failed"
        )

    logger.info("Data quality validation passed")
        # Incremental batch reporting
        # Incremental batch reporting
    try:
        report = generate_batch_report(s3_key)
        
        logger.info(
            "INCREMENTAL_REPORT | %s",
            json.dumps(report)
        )

    except Exception:
        logger.exception(
            "INCREMENTAL_REPORT_FAILED"
        )

        logger.warning(
            "Continuing transformation without batch report"
        )

    # ======================================================
    # 6. REMOVE DUPLICATES WITHIN BATCH
    # ======================================================

    df = df.sort_values(
        "scraped_at",
        ascending=False,
        kind="stable"
    )

    df = df.drop_duplicates(
        subset=["ad_archive_id"],
        keep="first"
    )

    duplicate_count = input_count - len(df)

    logger.info(
        "Duplicates removed: %s",
        duplicate_count
    )

    # ======================================================
    # 7. CLEAN TEXT FIELDS
    # ======================================================

    for column in [
        "page_name",
        "ad_text",
        "headline"
    ]:
        df[column] = (
            df[column]
            .astype("string")
            .str.strip()
        )

    # ======================================================
    # 8. CREATE ANALYTICS COLUMNS
    # ======================================================

    df["has_headline"] = (
        df["headline"].fillna("").ne("")
    )

    df["ad_text_length"] = (
        df["ad_text"].str.len()
    )

    # ======================================================
    # 9. GENERATE BATCH SUMMARY
    # ======================================================

    summary = {
        "raw_s3_key": s3_key,
        "input_records": input_count,
        "duplicates_removed": duplicate_count,
        "output_records": len(df),
        "validation_status": "PASSED"
    }

    logger.info(
        "BATCH_SUMMARY | %s",
        json.dumps(summary)
    )

    # ======================================================
    # 10. CONVERT DATA TO PARQUET
    # ======================================================

    buffer = BytesIO()

    df.to_parquet(
        buffer,
        engine="pyarrow",
        index=False
    )

    buffer.seek(0)

    batch_id = hashlib.sha256(
        s3_key.encode("utf-8")
    ).hexdigest()

    output_key = (
        f"cleaned/bmw_ads_{batch_id}.parquet"
    )

    # ======================================================
    # 11. UPLOAD CLEANED DATA TO S3
    # ======================================================

    if args.dry_run:

        logger.info(
            "DRY RUN: No S3 data modified"
        )

    else:

        s3.upload_fileobj(
            buffer,
            bucket,
            output_key
        )

        logger.info(
            "Parquet uploaded: %s",
            output_key
        )

    logger.info(
        "Final dataset shape: %s",
        df.shape
    )

    logger.info(
        "Transformation completed successfully"
    )

except Exception:

    logger.exception("Transformation failed")

    raise
