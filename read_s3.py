import boto3
import pandas as pd

s3 = boto3.client("s3", region_name="ap-south-1")

response = s3.get_object(
    Bucket="autoadbmw",
    Key="processed/bmw_ads.csv"
)

df = pd.read_csv(response["Body"])

print("Dataset loaded successfully!")
print(df.head())

print("Dataset shape:", df.shape)
print("Columns:", df.columns.tolist())
print("Missing values:\n", df.isnull().sum())
print("Duplicate records:", df.duplicated().sum())