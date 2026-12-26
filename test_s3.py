import boto3

s3 = boto3.client("s3", region_name="ap-south-1")

response = s3.list_objects_v2(Bucket="autoadbmw")

print("S3 connection successful!")
print("Number of objects:", response["KeyCount"])