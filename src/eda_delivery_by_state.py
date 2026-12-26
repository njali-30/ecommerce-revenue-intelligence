
import pandas as pd

# Load datasets
orders = pd.read_csv("data/processed/orders_cleaned.csv")
customers = pd.read_csv("data/processed/customers_cleaned.csv")
geo = pd.read_csv("data/processed/geolocation_by_zip.csv")

# Convert dates
date_columns = [
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for column in date_columns:
    orders[column] = pd.to_datetime(
        orders[column],
        errors="coerce"
    )

# Keep delivered orders with valid delivery dates
delivered = orders[
    orders["order_status"] == "delivered"
].dropna(subset=date_columns).copy()

# Calculate delivery delay
delivered["delay_days"] = (
    delivered["order_delivered_customer_date"]
    - delivered["order_estimated_delivery_date"]
).dt.total_seconds() / (24 * 60 * 60)

# Classify late orders
delivered["is_late"] = delivered["delay_days"] > 0

# Add customer postal code
delivered = delivered.merge(
    customers[["customer_id", "customer_zip_code_prefix"]],
    on="customer_id",
    how="left",
    validate="many_to_one"
)

# Add state
delivered = delivered.merge(
    geo[["zip_code_prefix", "state"]],
    left_on="customer_zip_code_prefix",
    right_on="zip_code_prefix",
    how="left",
    validate="many_to_one"
)

# Analyze delivery performance by state
state_delivery = (
    delivered.groupby("state", dropna=False)
    .agg(
        total_orders=("order_id", "count"),
        late_orders=("is_late", "sum"),
        average_delay_days=("delay_days", "mean")
    )
    .reset_index()
)

state_delivery["late_percentage"] = (
    state_delivery["late_orders"]
    / state_delivery["total_orders"]
) * 100

# Avoid drawing conclusions from very small samples
state_delivery = state_delivery[
    state_delivery["total_orders"] >= 100
]

state_delivery = state_delivery.sort_values(
    "late_percentage",
    ascending=False
)

print("=" * 65)
print("DELIVERY PERFORMANCE BY CUSTOMER STATE")
print("=" * 65)

print(state_delivery.to_string(index=False))

# Save report
state_delivery.to_csv(
    "reports/delivery_by_state.csv",
    index=False
)

print("\nState delivery analysis saved successfully.")
