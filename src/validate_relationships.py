
import pandas as pd

# Load datasets
orders = pd.read_csv("data/raw/olist_orders_dataset.csv")
items = pd.read_csv("data/raw/olist_order_items_dataset.csv")
payments = pd.read_csv("data/raw/olist_order_payments_dataset.csv")
reviews = pd.read_csv("data/raw/olist_order_reviews_dataset.csv")
products = pd.read_csv("data/raw/olist_products_dataset.csv")
customers = pd.read_csv("data/raw/olist_customers_dataset.csv")
sellers = pd.read_csv("data/raw/olist_sellers_dataset.csv")

print("=" * 60)
print("FOREIGN KEY RELATIONSHIP VALIDATION")
print("=" * 60)

# 1. Order items -> Orders
print("\n1. Items with unknown order IDs:")
print((~items["order_id"].isin(orders["order_id"])).sum())

# 2. Order items -> Products
print("\n2. Items with unknown product IDs:")
print((~items["product_id"].isin(products["product_id"])).sum())

# 3. Order items -> Sellers
print("\n3. Items with unknown seller IDs:")
print((~items["seller_id"].isin(sellers["seller_id"])).sum())

# 4. Payments -> Orders
print("\n4. Payments with unknown order IDs:")
print((~payments["order_id"].isin(orders["order_id"])).sum())

# 5. Reviews -> Orders
print("\n5. Reviews with unknown order IDs:")
print((~reviews["order_id"].isin(orders["order_id"])).sum())

# 6. Orders -> Customers
print("\n6. Orders with unknown customer IDs:")
print((~orders["customer_id"].isin(customers["customer_id"])).sum())

# 7. Check order items per order
items_per_order = items.groupby("order_id").size()

print("\n7. Order item count summary:")
print(items_per_order.describe())

# 8. Check payment totals per order
payments_per_order = payments.groupby("order_id").size()

print("\n8. Payment record count summary:")
print(payments_per_order.describe())

# 9. Check reviews per order
reviews_per_order = reviews.groupby("order_id").size()

print("\n9. Review record count summary:")
print(reviews_per_order.describe())

print("\nRelationship validation completed.")



# 10. Investigate orders without related records

print("\n" + "=" * 60)
print("ORDERS WITHOUT RELATED RECORDS")
print("=" * 60)

# Count related records for every order
order_summary = orders[["order_id", "order_status"]].copy()

order_summary["item_count"] = (
    order_summary["order_id"].map(items_per_order).fillna(0)
)

order_summary["payment_count"] = (
    order_summary["order_id"].map(payments_per_order).fillna(0)
)

order_summary["review_count"] = (
    order_summary["order_id"].map(reviews_per_order).fillna(0)
)

# Count orders without each type of record
print("\nOrders without items:")
print((order_summary["item_count"] == 0).sum())

print("\nOrders without payments:")
print((order_summary["payment_count"] == 0).sum())

print("\nOrders without reviews:")
print((order_summary["review_count"] == 0).sum())

# Examine missing relationships by order status
print("\nMissing related records by order status:")

for column in ["item_count", "payment_count", "review_count"]:
    print(f"\nOrders without {column.replace('_count', '')}:")
    missing_by_status = (
        order_summary[order_summary[column] == 0]
        ["order_status"]
        .value_counts()
    )
    print(missing_by_status.to_string())
