import boto3

s3 = boto3.client("s3", region_name="ap-south-1")

s3.upload_file(
    "processed/bmw_ads.csv",
    "autoadbmw",
    "processed/bmw_ads.csv"
)

print("BMW dataset uploaded successfully!")