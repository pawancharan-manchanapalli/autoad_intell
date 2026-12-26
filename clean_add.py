import pandas as pd
from pathlib import Path
import ast

# 1. Load the processed dataset
df = pd.read_csv(
    "processed/bmw_ads.csv",
    dtype={"adArchiveId": str}
)

print("Original records:", len(df))

# 2. Remove duplicate advertisement IDs
df = df.drop_duplicates(subset=["adArchiveId"])

# 3. Clean advertisement text
df["adText"] = (
    df["adText"]
    .str.replace(r"\s+", " ", regex=True)
    .str.strip()
)

# 4. Handle missing headlines
df["headline"] = df["headline"].fillna("")

# 5. Standardize date format
df["startedAt"] = pd.to_datetime(
    df["startedAt"], errors="coerce"
).dt.strftime("%Y-%m-%d")

# 6. Format platform names
df["platforms"] = df["platforms"].apply(
    lambda x: ", ".join(ast.literal_eval(x))
    if pd.notna(x) else ""
)

# 7. Standardize numeric fields
df["daysActive"] = pd.to_numeric(
    df["daysActive"], errors="coerce"
)

# 8. Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# 9. Create cleaned folder
Path("cleaned").mkdir(exist_ok=True)

# 10. Save cleaned dataset
df.to_csv("cleaned/bmw_ads_cleaned.csv", index=False)

print("\nTotal cleaned records:", len(df))
print("Data cleaning completed successfully!")