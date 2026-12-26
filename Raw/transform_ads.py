import boto3
import pandas as pd
import json
from io import BytesIO

# AWS connection
s3 = boto3.client("s3", region_name="ap-south-1")
bucket = "autoadbmw"

# 1. Find the latest raw JSON file
paginator = s3.get_paginator("list_objects_v2")

files = [
    obj
    for page in paginator.paginate(
        Bucket=bucket, Prefix="raw/bmw_ads_"
    )
    for obj in page.get("Contents", [])
    if obj["Key"].endswith(".json")
]

if not files:
    raise ValueError("No raw JSON files found")

latest_file = max(files, key=lambda x: x["Key"])

print("Processing:", latest_file["Key"])

# 2. Read JSON from S3
response = s3.get_object(
    Bucket=bucket,
    Key=latest_file["Key"]
)

ads = json.loads(response["Body"].read())

# 3. Select required fields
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

# 4. Standardize column names
df.columns = (
    df.columns
    .str.replace(
        r"([a-z0-9])([A-Z])",
        r"\1_\2",
        regex=True
    )
    .str.lower()
)

# 5. Remove duplicate advertisements
df["ad_archive_id"] = df["ad_archive_id"].astype("string")
df = df.drop_duplicates(subset=["ad_archive_id"])

# 6. Convert data types
for column in ["started_at", "last_shown_at", "scraped_at"]:
    df[column] = pd.to_datetime(
        df[column], errors="coerce", utc=True
    )

df["days_active"] = pd.to_numeric(
    df["days_active"], errors="coerce"
)

# 7. Clean text fields
for column in ["page_name", "ad_text", "headline"]:
    df[column] = df[column].astype("string").str.strip()

# 8. Create analytics columns
df["has_headline"] = df["headline"].fillna("").ne("")
df["ad_text_length"] = df["ad_text"].str.len()

# 9. Convert to Parquet
buffer = BytesIO()
df.to_parquet(buffer, engine="pyarrow", index=False)
buffer.seek(0)

# 10. Upload cleaned dataset
s3.upload_fileobj(
    buffer,
    bucket,
    "cleaned/bmw_ads.parquet"
)

print("Transformation completed successfully!")
print("Final dataset shape:", df.shape)
print("Parquet file uploaded successfully!")