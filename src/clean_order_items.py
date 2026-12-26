
import pandas as pd

# Load order items dataset
items = pd.read_csv(
    "data/raw/olist_order_items_dataset.csv"
)

print("Original dataset shape:", items.shape)

# Convert shipping limit date
items["shipping_limit_date"] = pd.to_datetime(
    items["shipping_limit_date"],
    errors="coerce"
)

print("\nShipping limit date data type:")
print(items["shipping_limit_date"].dtype)

print(
    "Missing shipping limit dates:",
    items["shipping_limit_date"].isnull().sum()
)

# Check the composite key
print("\nDuplicate order-item combinations:",
      items.duplicated(
          subset=["order_id", "order_item_id"]
      ).sum())

# Check missing values
print("\nMissing values:")
print(items.isnull().sum())

# Check price and freight values
print("\nPrice statistics:")
print(items["price"].describe())

print("\nFreight statistics:")
print(items["freight_value"].describe())

# Check invalid negative values
print("\nZero or negative prices:",
      (items["price"] <= 0).sum())

print("Negative freight values:",
      (items["freight_value"] < 0).sum())

# Create item total including freight
items["item_total_with_freight"] = (
    items["price"] + items["freight_value"]
)

# Save cleaned dataset
output_path = "data/processed/order_items_cleaned.csv"

items.to_csv(output_path, index=False)

print("\nCleaned dataset shape:", items.shape)
print("Saved to:", output_path)
