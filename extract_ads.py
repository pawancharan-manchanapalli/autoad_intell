import os
import json
import requests
from pathlib import Path
from datetime import datetime, timezone
from dotenv import load_dotenv
import boto3

# Load private API configuration
load_dotenv()

api_url = os.getenv("APIFY_API_URL")

if not api_url:
    raise ValueError("Apify API URL is missing")

# Load Actor input configuration
with open("config/apify_input.json", encoding="utf-8") as file:
    payload = json.load(file)

# Automated advertisement extraction
print("Starting Apify extraction...")

try:
    response = requests.post(
        api_url,
        json=payload,
        timeout=310
    )
except requests.RequestException:
    raise RuntimeError("Apify connection failed") from None

if not response.ok:
    raise RuntimeError(
        f"Apify returned HTTP {response.status_code}"
    )

ads = response.json()

if not isinstance(ads, list):
    raise ValueError("Unexpected dataset format")

# Create raw data directory
Path("Raw").mkdir(exist_ok=True)

# Generate unique filename
timestamp = datetime.now(timezone.utc).strftime(
    "%Y%m%d_%H%M%S_%f"
)

file_path = Path("Raw") / f"bmw_ads_{timestamp}.json"

# Save extracted advertisements
with open(file_path, "w", encoding="utf-8") as file:
    json.dump(ads, file, indent=4, ensure_ascii=False)

print("Extraction successful!")
print("Total advertisements:", len(ads))
print("Saved to:", file_path)

# Automatically upload raw data to AWS S3
s3 = boto3.client("s3")

bucket_name = "autoadbmw"

s3_key = f"raw/{file_path.name}"

s3.upload_file(str(file_path), bucket_name, s3_key)

print("S3 upload successful!")
print(f"S3_KEY={s3_key}")