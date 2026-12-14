import pandas as pd

# Load Dataset
df = pd.read_csv("data/raw/Zomato_Dataset.csv")

print("========== ZOMATO DATA ANALYSIS ==========")

# Dataset Shape
print("\nDataset Shape:")
print(df.shape)

# First 5 Records
print("\nFirst 5 Records:")
print(df.head())

# Column Names
print("\nColumn Names:")
print(df.columns.tolist())

# Dataset Information
print("\nDataset Information:")
df.info()

# Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Duplicate Records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Statistical Summary
print("\nStatistical Summary:")
print(df.describe())