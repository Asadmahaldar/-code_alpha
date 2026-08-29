import pandas as pd
import matplotlib.pyplot as plt

# Load the scraped dataset
df = pd.read_csv("books_scraped_dataset.csv")

print("DATASET OVERVIEW")
print("----------------")
print("Rows:", len(df))
print("Columns:", len(df.columns))

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:", df.duplicated().sum())

# Convert price to numeric
df["Price Numeric"] = (
    df["Price"]
    .astype(str)
    .str.replace("£", "", regex=False)
    .str.replace(",", "", regex=False)
)
df["Price Numeric"] = pd.to_numeric(df["Price Numeric"], errors="coerce")

# Convert rating words to numbers
rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}
df["Rating Numeric"] = df["Rating"].map(rating_map)

print("\nDESCRIPTIVE STATISTICS")
print("----------------------")
print(df["Price Numeric"].describe())

print("\nAverage Price:", round(df["Price Numeric"].mean(), 2))
print("Median Price:", round(df["Price Numeric"].median(), 2))
print("Average Rating:", round(df["Rating Numeric"].mean(), 2))

print("\nRating Distribution:")
print(df["Rating"].value_counts())

print("\nMost Expensive Books:")
print(df.nlargest(5, "Price Numeric")[["Book Title", "Price"]])

print("\nPotential Price Outliers:")
q1 = df["Price Numeric"].quantile(0.25)
q3 = df["Price Numeric"].quantile(0.75)
iqr = q3 - q1
lower = q1 - 1.5 * iqr
upper = q3 + 1.5 * iqr
outliers = df[
    (df["Price Numeric"] < lower) |
    (df["Price Numeric"] > upper)
]
print(outliers[["Book Title", "Price"]])

# Visualization 1: price distribution
plt.figure(figsize=(8, 5))
plt.hist(df["Price Numeric"].dropna(), bins=10)
plt.title("Distribution of Book Prices")
plt.xlabel("Price (£)")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("price_distribution.png", dpi=150)
plt.show()

# Visualization 2: rating distribution
rating_order = ["One", "Two", "Three", "Four", "Five"]
counts = df["Rating"].value_counts().reindex(rating_order).fillna(0)

plt.figure(figsize=(8, 5))
plt.bar(rating_order, counts)
plt.title("Book Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("rating_distribution.png", dpi=150)
plt.show()

# Visualization 3: price vs rating
plt.figure(figsize=(8, 5))
plt.scatter(df["Rating Numeric"], df["Price Numeric"])
plt.title("Book Price vs Rating")
plt.xlabel("Rating")
plt.ylabel("Price (£)")
plt.tight_layout()
plt.savefig("price_vs_rating.png", dpi=150)
plt.show()

# Save cleaned dataset
df.to_csv("eda_cleaned_dataset.csv", index=False)

print("\nEDA completed successfully.")
