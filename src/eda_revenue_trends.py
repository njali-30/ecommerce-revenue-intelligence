
import pandas as pd
import matplotlib.pyplot as plt
import os

# Load cleaned datasets
orders = pd.read_csv("data/processed/orders_cleaned.csv")
items = pd.read_csv("data/processed/order_items_cleaned.csv")

# Convert purchase timestamp
orders["order_purchase_timestamp"] = pd.to_datetime(
    orders["order_purchase_timestamp"]
)

# Aggregate item values at order level
order_revenue = (
    items.groupby("order_id", as_index=False)
    .agg(
        item_revenue=("price", "sum"),
        freight_revenue=("freight_value", "sum")
    )
)

# Merge with orders
sales = orders.merge(
    order_revenue,
    on="order_id",
    how="left",
    validate="one_to_one"
)

# Identify orders without item records
sales["item_revenue"] = sales["item_revenue"].fillna(0)
sales["freight_revenue"] = sales["freight_revenue"].fillna(0)

# Create purchase month
sales["purchase_month"] = (
    sales["order_purchase_timestamp"].dt.to_period("M")
)

# Revenue analysis by order status
print("=" * 60)
print("REVENUE ANALYSIS BY ORDER STATUS")
print("=" * 60)

status_analysis = (
    sales.groupby("order_status")
    .agg(
        order_count=("order_id", "count"),
        item_revenue=("item_revenue", "sum"),
        freight_revenue=("freight_revenue", "sum")
    )
    .sort_values("item_revenue", ascending=False)
)

print(status_analysis.to_string())

# Monthly revenue from delivered orders
delivered = sales[sales["order_status"] == "delivered"]

monthly_revenue = (
    delivered.groupby("purchase_month")
    .agg(
        delivered_orders=("order_id", "count"),
        item_revenue=("item_revenue", "sum")
    )
    .reset_index()
)

monthly_revenue["purchase_month"] = (
    monthly_revenue["purchase_month"].astype(str)
)

print("\n" + "=" * 60)
print("MONTHLY DELIVERED ORDER REVENUE")
print("=" * 60)

print(monthly_revenue.to_string(index=False))

# Potential revenue at risk
at_risk = sales[
    sales["order_status"].isin(["canceled", "unavailable"])
]

print("\n" + "=" * 60)
print("POTENTIAL REVENUE AT RISK")
print("=" * 60)

print("Canceled and unavailable orders:",
      len(at_risk))

print("Associated item value: R$",
      round(at_risk["item_revenue"].sum(), 2))

# Create reports folder
os.makedirs("reports/figures", exist_ok=True)

# Plot monthly delivered item revenue
plt.figure(figsize=(14, 6))

plt.plot(
    monthly_revenue["purchase_month"],
    monthly_revenue["item_revenue"],
    marker="o"
)

plt.title("Monthly Delivered Order Item Revenue")
plt.xlabel("Purchase Month")
plt.ylabel("Item Revenue (R$)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

plt.savefig(
    "reports/figures/monthly_delivered_revenue.png"
)

plt.show()

print("\nChart saved successfully.")
