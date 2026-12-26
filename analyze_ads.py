import pandas as pd

# Load cleaned dataset
df = pd.read_csv("cleaned/bmw_ads_cleaned.csv")

# Count total advertisements
print("Total advertisements:", len(df))

# Count advertisements by format
ad_counts = df["format"].value_counts()

print("\nAdvertisements by format:")
print(ad_counts)