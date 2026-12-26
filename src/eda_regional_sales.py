
import pandas as pd

# Load cleaned datasets
orders = pd.read_csv("data/processed/orders_cleaned.csv")
customers = pd.read_csv("data/processed/customers_cleaned.csv")
items = pd.read_csv("data/processed/order_items_cleaned.csv")
geo = pd.read_csv("data/processed/geolocation_by_zip.csv")

# Keep delivered orders
delivered_orders = orders[
    orders["order_status"] == "delivered"
].copy()

# Calculate item revenue at order level
order_revenue = (
    items.groupby("order_id", as_index=False)
    .agg(item_revenue=("price", "sum"))
)

# Add revenue to delivered orders
sales = delivered_orders.merge(
    order_revenue,
    on="order_id",
    how="left",
    validate="one_to_one"
)

# Add customer location
sales = sales.merge(
    customers[
        ["customer_id", "customer_zip_code_prefix"]
    ],
    on="customer_id",
    how="left",
    validate="many_to_one"
)

# Add representative state for each postal prefix
sales = sales.merge(
    geo[
        [
            "zip_code_prefix",
            "state",
            "has_multiple_states"
        ]
    ],
    left_on="customer_zip_code_prefix",
    right_on="zip_code_prefix",
    how="left",
    validate="many_to_one"
)

# Analyze state-level sales
regional_analysis = (
    sales.groupby("state", dropna=False)
    .agg(
        total_orders=("order_id", "nunique"),
        total_revenue=("item_revenue", "sum"),
        ambiguous_prefix_orders=("has_multiple_states", "sum")
    )
    .sort_values("total_revenue", ascending=False)
    .reset_index()
)

regional_analysis["revenue_percentage"] = (
    regional_analysis["total_revenue"]
    / regional_analysis["total_revenue"].sum()
) * 100

print("=" * 65)
print("TOP 15 STATES BY DELIVERED ITEM REVENUE")
print("=" * 65)

print(regional_analysis.head(15).to_string(index=False))

print("\n" + "=" * 65)
print("REGIONAL DATA QUALITY")
print("=" * 65)

print("Orders without a mapped state:",
      sales["state"].isna().sum())

print("Orders associated with ambiguous state prefixes:",
      sales["has_multiple_states"].fillna(False).sum())

# Save results
regional_analysis.to_csv(
    "reports/regional_sales.csv",
    index=False
)

print("\nRegional analysis saved successfully.")
