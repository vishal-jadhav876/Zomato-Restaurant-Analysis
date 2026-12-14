import pandas as pd
import numpy as np

print("=" * 50)
print("       ZOMATO DATA CLEANING")
print("=" * 50)

# 1. Load Dataset
df = pd.read_csv("data/raw/Zomato_Dataset.csv")

print("\nOriginal Dataset Shape:", df.shape)

# 2. Remove Duplicate Records
df.drop_duplicates(inplace=True)

# 3. Handle Missing Values
df["Cuisines"] = df["Cuisines"].fillna("Unknown")

# 4. Remove Extra Spaces from Text Columns
text_columns = df.select_dtypes(include=["object", "str"]).columns

for col in text_columns:
    df[col] = df[col].str.strip()

# 5. Check Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# 6. Check Duplicate Records
print("\nDuplicate Records:", df.duplicated().sum())

# 7. Check Invalid Ratings
print("\nInvalid Ratings:")
print(df[(df["Rating"] < 0) | (df["Rating"] > 5)].shape)

# 8. Check Invalid Price Range
print("\nInvalid Price Range:")
print(df[~df["Price_range"].between(1, 4)].shape)

# 9. Check Cost Outliers
print("\nAverage Cost Statistics:")
print(df["Average_Cost_for_two"].describe())

# 10. Save Clean Dataset
df.to_csv(
    "data/processed/zomato_cleaned.csv",
    index=False
)

print("\n" + "=" * 50)
print("DATA CLEANING COMPLETED SUCCESSFULLY!")
print("Final Dataset Shape:", df.shape)
print("Total Missing Values:", df.isnull().sum().sum())
print("Clean Dataset Saved Successfully!")
print("=" * 50)