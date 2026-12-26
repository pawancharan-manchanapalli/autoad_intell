
"""
AutoAd Intelligence - Incremental Batch Report
"""

import argparse
import json
import boto3

from athena_service import execute_query


def generate_batch_report(s3_key):

    # 1. Connect to AWS S3
    s3 = boto3.client(
        "s3",
        region_name="ap-south-1"
    )

    # 2. Read existing raw JSON
    response = s3.get_object(
        Bucket="autoadbmw",
        Key=s3_key
    )

    ads = json.loads(response["Body"].read())

    if not isinstance(ads, list) or not ads:
        raise ValueError("Invalid or empty dataset")

    # 3. Collect unique incoming IDs
    incoming_ids = set()

    for ad in ads:

        ad_id = ad.get("adArchiveId")

        if ad_id is None or not str(ad_id).strip():
            raise ValueError("Missing advertisement ID")

        incoming_ids.add(str(ad_id).strip())

    # 4. Fetch existing IDs from Athena
    sql = """
        SELECT DISTINCT TRIM(ad_archive_id) AS ad_archive_id
        FROM autoad_intell.bmw_ads_latest
        WHERE ad_archive_id IS NOT NULL
          AND TRIM(ad_archive_id) <> ''
    """

    existing_data = execute_query(sql)

    existing_ids = set(
        existing_data["ad_archive_id"]
        .dropna()
        .astype(str)
        .str.strip()
    )

    # 5. Compare incoming and existing IDs
    new_ids = incoming_ids - existing_ids

    repeated_ids = incoming_ids & existing_ids

    projected_ids = existing_ids | incoming_ids

    # 6. Generate report
    report = {
        "raw_records": len(ads),
        "unique_incoming_ads": len(incoming_ids),
        "within_batch_duplicates": (
            len(ads) - len(incoming_ids)
        ),
        "existing_database_ads": len(existing_ids),
        "existing_ads_in_batch": len(repeated_ids),
        "new_ads": len(new_ids),
        "projected_total_ads": len(projected_ids)
    }

    print("\nAUTOAD INCREMENTAL BATCH REPORT")
    print("=" * 50)

    print(json.dumps(report, indent=4))

    print("=" * 50)
    print("Report completed successfully")
    print("No advertising data modified")

    return report


if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument("s3_key")

    args = parser.parse_args()

    generate_batch_report(args.s3_key)
