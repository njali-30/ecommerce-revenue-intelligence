
import pandas as pd

# Load customers dataset
customers = pd.read_csv(
    "data/raw/olist_customers_dataset.csv"
)

print("Original dataset shape:", customers.shape)

# Check unique customer records
print("\nUnique customer IDs:",
      customers["customer_id"].nunique())

print("Unique actual customers:",
      customers["customer_unique_id"].nunique())

# Check duplicate customer IDs
print("\nDuplicate customer IDs:",
      customers["customer_id"].duplicated().sum())

# Check missing values
print("\nMissing values:")
print(customers.isnull().sum())

# Save cleaned dataset
output_path = "data/processed/customers_cleaned.csv"

customers.to_csv(output_path, index=False)

print("\nCleaned dataset shape:", customers.shape)
print("Saved to:", output_path)
