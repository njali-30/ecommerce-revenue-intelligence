
import pandas as pd

# Load cleaned datasets
orders = pd.read_csv("data/processed/orders_cleaned.csv")
items = pd.read_csv("data/processed/order_items_cleaned.csv")
sellers = pd.read_csv("data/processed/sellers_cleaned.csv")

# Keep delivered orders
delivered_orders = orders[
    orders["order_status"] == "delivered"
][["order_id"]]

# Keep items belonging to delivered orders
delivered_items = items.merge(
    delivered_orders,
    on="order_id",
    how="inner",
    validate="many_to_one"
)

# Add seller information
seller_sales = delivered_items.merge(
    sellers,
    on="seller_id",
    how="left",
    validate="many_to_one"
)

# Analyze individual seller performance
seller_analysis = (
    seller_sales.groupby("seller_id")
    .agg(
        total_orders=("order_id", "nunique"),
        total_items=("order_item_id", "count"),
        total_revenue=("price", "sum"),
        average_item_price=("price", "mean")
    )
    .reset_index()
    .sort_values("total_revenue", ascending=False)
)

print("=" * 65)
print("TOP 15 SELLERS BY DELIVERED ITEM REVENUE")
print("=" * 65)

print(seller_analysis.head(15).to_string(index=False))

# Analyze seller performance by state
state_analysis = (
    seller_sales.groupby("seller_state")
    .agg(
        seller_count=("seller_id", "nunique"),
        total_orders=("order_id", "nunique"),
        total_items=("order_item_id", "count"),
        total_revenue=("price", "sum")
    )
    .reset_index()
    .sort_values("total_revenue", ascending=False)
)

print("\n" + "=" * 65)
print("SELLER PERFORMANCE BY STATE")
print("=" * 65)

print(state_analysis.head(15).to_string(index=False))

# Save reports
seller_analysis.to_csv(
    "reports/seller_performance.csv",
    index=False
)

state_analysis.to_csv(
    "reports/seller_state_performance.csv",
    index=False
)

print("\nSeller analysis saved successfully.")
