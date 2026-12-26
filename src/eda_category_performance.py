
import pandas as pd
import matplotlib.pyplot as plt
import os

# Load datasets
items = pd.read_csv("data/processed/order_items_cleaned.csv")
products = pd.read_csv("data/processed/products_cleaned.csv")
orders = pd.read_csv("data/processed/orders_cleaned.csv")

# Keep delivered orders only
delivered_orders = orders[
    orders["order_status"] == "delivered"
][["order_id"]]

# Filter order items belonging to delivered orders
delivered_items = items.merge(
    delivered_orders,
    on="order_id",
    how="inner",
    validate="many_to_one"
)

# Join product category
category_sales = delivered_items.merge(
    products[["product_id", "category_name_english"]],
    on="product_id",
    how="left",
    validate="many_to_one"
)

# Analyze category performance
category_analysis = (
    category_sales.groupby("category_name_english")
    .agg(
        total_items=("order_item_id", "count"),
        total_revenue=("price", "sum"),
        average_item_price=("price", "mean")
    )
    .sort_values("total_revenue", ascending=False)
    .reset_index()
)

print("=" * 65)
print("TOP 15 PRODUCT CATEGORIES BY REVENUE")
print("=" * 65)

print(category_analysis.head(15).to_string(index=False))

# Save complete analysis
os.makedirs("reports", exist_ok=True)

category_analysis.to_csv(
    "reports/category_performance.csv",
    index=False
)

# Plot top 10 categories
top_10 = category_analysis.head(10).sort_values(
    "total_revenue"
)

plt.figure(figsize=(12, 7))

plt.barh(
    top_10["category_name_english"],
    top_10["total_revenue"]
)

plt.title("Top 10 Product Categories by Revenue")
plt.xlabel("Item Revenue (R$)")
plt.ylabel("Product Category")
plt.tight_layout()

os.makedirs("reports/figures", exist_ok=True)

plt.savefig(
    "reports/figures/top_categories_by_revenue.png"
)

plt.show()

print("\nCategory analysis saved successfully.")
