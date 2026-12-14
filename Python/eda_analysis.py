import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Clean Dataset
df = pd.read_csv("data/processed/zomato_cleaned.csv")

sns.set_theme(style="whitegrid")

print("=" * 50)
print("       ZOMATO EXPLORATORY DATA ANALYSIS")
print("=" * 50)

# 1. Top 10 Cities
print("\nTop 10 Cities:")
print(df["City"].value_counts().head(10))

# 2. Top 10 Restaurant Names
print("\nTop 10 Restaurant Names:")
print(df["RestaurantName"].value_counts().head(10))

# 3. Top 10 Cuisines
print("\nTop 10 Cuisines:")
print(df["Cuisines"].value_counts().head(10))

# 4. Country-wise Restaurants
print("\nCountry-wise Restaurant Distribution:")
print(df["CountryCode"].value_counts())

# 5. Rating Distribution
print("\nRating Distribution:")
print(df["Rating"].value_counts().sort_index())

# 6. Price Range Analysis
print("\nPrice Range:")
print(df["Price_range"].value_counts().sort_index())

# 7. Online Delivery Analysis
print("\nOnline Delivery:")
print(df["Has_Online_delivery"].value_counts())

# 8. Table Booking Analysis
print("\nTable Booking:")
print(df["Has_Table_booking"].value_counts())

# 9. Average Cost
print("\nAverage Cost for Two:")
print(df["Average_Cost_for_two"].mean())

# 10. Average Votes
print("\nAverage Votes:")
print(df["Votes"].mean())

# Visualization 1: Top 10 Cities
plt.figure(figsize=(12, 6))
df["City"].value_counts().head(10).plot(kind="bar")
plt.title("Top 10 Cities by Restaurant Count")
plt.xlabel("City")
plt.ylabel("Number of Restaurants")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("reports/top_10_cities.png")
plt.show()

# Visualization 2: Rating Distribution
plt.figure(figsize=(10, 5))
sns.histplot(df["Rating"], bins=20, kde=True)
plt.title("Restaurant Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("reports/rating_distribution.png")
plt.show()

# Visualization 3: Price Range
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="Price_range")
plt.title("Restaurant Price Range Distribution")
plt.xlabel("Price Range")
plt.ylabel("Restaurant Count")
plt.tight_layout()
plt.savefig("reports/price_range.png")
plt.show()

print("\nEDA ANALYSIS COMPLETED SUCCESSFULLY!")