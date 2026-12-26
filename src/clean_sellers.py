
import pandas as pd

# Load sellers dataset
sellers = pd.read_csv(
    "data/raw/olist_sellers_dataset.csv"
)

print("Original dataset shape:", sellers.shape)

# Check unique seller IDs
print("\nUnique seller IDs:",
      sellers["seller_id"].nunique())

# Check duplicate seller IDs
print("Duplicate seller IDs:",
      sellers["seller_id"].duplicated().sum())

# Check missing values
print("\nMissing values:")
print(sellers.isnull().sum())

# Check seller distribution by state
print("\nTop 10 seller states:")
print(sellers["seller_state"].value_counts().head(10))

# Save cleaned dataset
output_path = "data/processed/sellers_cleaned.csv"

sellers.to_csv(output_path, index=False)

print("\nCleaned dataset shape:", sellers.shape)
print("Saved to:", output_path)
