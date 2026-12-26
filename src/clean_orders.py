
import pandas as pd

# Load the original orders dataset
orders = pd.read_csv("data/raw/olist_orders_dataset.csv")

print("Original dataset shape:", orders.shape)

# Date columns that need conversion
date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

print("\nConverting date columns...")

for column in date_columns:

    # Count missing values before conversion
    missing_before = orders[column].isnull().sum()

    # Convert text to datetime
    orders[column] = pd.to_datetime(
        orders[column],
        errors="coerce"
    )

    # Count values that failed conversion
    invalid_dates = (
        orders[column].isnull().sum() - missing_before
    )

    print(f"\n{column}")
    print("Originally missing:", missing_before)
    print("Invalid conversions:", invalid_dates)

# Save the cleaned dataset
output_path = "data/processed/orders_cleaned.csv"

orders.to_csv(output_path, index=False)

print("\nCleaned dataset shape:", orders.shape)
print("Saved to:", output_path)

print("\nFinal date column data types:")
print(orders[date_columns].dtypes)
