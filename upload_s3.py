import boto3

s3 = boto3.client("s3", region_name="ap-south-1")

s3.put_object(
    Bucket="autoadbmw",
    Key="test/sample.txt",
    Body="Welcome to AutoAd Intelligence!"
)

print("File uploaded successfully!")