
import pandas as pd

# Load cleaned datasets
orders = pd.read_csv("data/processed/orders_cleaned.csv")
customers = pd.read_csv("data/processed/customers_cleaned.csv")
items = pd.read_csv("data/processed/order_items_cleaned.csv")

# Keep delivered orders only
delivered_orders = orders[
    orders["order_status"] == "delivered"
].copy()

# Calculate item revenue for each order
order_revenue = (
    items.groupby("order_id", as_index=False)
    .agg(item_revenue=("price", "sum"))
)

# Connect orders with actual customer identities
customer_orders = delivered_orders.merge(
    customers[["customer_id", "customer_unique_id"]],
    on="customer_id",
    how="left",
    validate="many_to_one"
)

# Add order revenue
customer_orders = customer_orders.merge(
    order_revenue,
    on="order_id",
    how="left",
    validate="one_to_one"
)

# Calculate customer-level performance
customer_summary = (
    customer_orders.groupby("customer_unique_id")
    .agg(
        total_orders=("order_id", "nunique"),
        total_revenue=("item_revenue", "sum")
    )
    .reset_index()
)

# Classify customers
customer_summary["customer_type"] = customer_summary[
    "total_orders"
].apply(
    lambda count: "Repeat Customer" if count > 1
    else "One-time Customer"
)

# Summary by customer type
behavior_analysis = (
    customer_summary.groupby("customer_type")
    .agg(
        customer_count=("customer_unique_id", "count"),
        total_orders=("total_orders", "sum"),
        total_revenue=("total_revenue", "sum"),
        average_revenue_per_customer=("total_revenue", "mean")
    )
)

# Calculate revenue contribution percentage
behavior_analysis["revenue_percentage"] = (
    behavior_analysis["total_revenue"]
    / behavior_analysis["total_revenue"].sum()
) * 100

print("=" * 65)
print("CUSTOMER PURCHASING BEHAVIOUR")
print("=" * 65)

print(behavior_analysis.to_string())

print("\n" + "=" * 65)
print("OVERALL CUSTOMER METRICS")
print("=" * 65)

print("Total customers:",
      customer_summary["customer_unique_id"].nunique())

print("Repeat customers:",
      (customer_summary["total_orders"] > 1).sum())

print("Maximum orders by one customer:",
      customer_summary["total_orders"].max())

print("Average orders per customer:",
      round(customer_summary["total_orders"].mean(), 2))

# Save customer-level analysis
customer_summary.to_csv(
    "reports/customer_behavior.csv",
    index=False
)

print("\nCustomer analysis saved successfully.")
