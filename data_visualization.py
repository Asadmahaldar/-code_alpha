import pandas as pd
import matplotlib.pyplot as plt

# Load Task 1 dataset
df = pd.read_csv("books_scraped_dataset.csv")

# Convert price from text to numeric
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

# 1. Price distribution
plt.figure(figsize=(9, 5.5))
plt.hist(df["Price Numeric"].dropna(), bins=10)
plt.title("Distribution of Book Prices")
plt.xlabel("Price (£)")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("01_price_distribution.png", dpi=150)
plt.show()

# 2. Rating distribution
rating_order = ["One", "Two", "Three", "Four", "Five"]
rating_counts = df["Rating"].value_counts().reindex(rating_order).fillna(0)

plt.figure(figsize=(9, 5.5))
plt.bar(rating_order, rating_counts)
plt.title("Book Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("02_rating_distribution.png", dpi=150)
plt.show()

# 3. Price vs rating
plt.figure(figsize=(9, 5.5))
plt.scatter(df["Rating Numeric"], df["Price Numeric"])
plt.title("Book Price vs Rating")
plt.xlabel("Rating (1 = One, 5 = Five)")
plt.ylabel("Price (£)")
plt.xticks([1, 2, 3, 4, 5])
plt.tight_layout()
plt.savefig("03_price_vs_rating.png", dpi=150)
plt.show()

# 4. Top 10 expensive books
top10 = df.nlargest(min(10, len(df)), "Price Numeric").sort_values("Price Numeric")

plt.figure(figsize=(10, 6))
plt.barh(top10["Book Title"], top10["Price Numeric"])
plt.title("Top 10 Most Expensive Books")
plt.xlabel("Price (£)")
plt.tight_layout()
plt.savefig("04_top_10_expensive.png", dpi=150)
plt.show()

# Save analysis-ready data
df.to_csv("visualization_ready_dataset.csv", index=False)

print("Data visualization completed successfully.")
print("Generated 4 charts and visualization_ready_dataset.csv")
