
import pandas as pd

# Load orders dataset
orders = pd.read_csv(
    "data/raw/olist_orders_dataset.csv"
)

print("=" * 60)
print("ORDER STATUS ANALYSIS")
print("=" * 60)

# 1. Count orders by status
print("\n1. Orders by status")

print(
    orders["order_status"]
    .value_counts()
)

# 2. Analyze missing dates by order status
date_columns = [
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

print("\n2. Missing dates by order status")

missing_analysis = (
    orders.groupby("order_status")[date_columns]
    .agg(lambda column: column.isnull().sum())
)

print(missing_analysis.to_string())

# 3. Check total orders by status
print("\n3. Order status summary")

summary = (
    orders.groupby("order_status")
    .agg(
        total_orders=("order_id", "count"),
        unique_customers=("customer_id", "nunique")
    )
    .sort_values("total_orders", ascending=False)
)

print(summary)

# 4. Convert purchase timestamps to datetime
orders["order_purchase_timestamp"] = pd.to_datetime(
    orders["order_purchase_timestamp"],
    errors="coerce"
)

print("\n4. Purchase date range")

print("Earliest purchase:")
print(orders["order_purchase_timestamp"].min())

print("\nLatest purchase:")
print(orders["order_purchase_timestamp"].max())

print("\nInvalid purchase timestamps:")
print(
    orders["order_purchase_timestamp"].isnull().sum()
)

print("\nOrder investigation completed.")
