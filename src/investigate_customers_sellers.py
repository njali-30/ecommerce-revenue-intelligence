
import pandas as pd

# Load datasets
customers = pd.read_csv("data/raw/olist_customers_dataset.csv")
sellers = pd.read_csv("data/raw/olist_sellers_dataset.csv")
orders = pd.read_csv("data/raw/olist_orders_dataset.csv")
items = pd.read_csv("data/raw/olist_order_items_dataset.csv")

print("=" * 60)
print("CUSTOMER DATASET ANALYSIS")
print("=" * 60)

# 1. Dataset shape
print("\n1. Dataset shape:")
print(customers.shape)

# 2. Missing values
print("\n2. Missing values:")
print(customers.isnull().sum().to_string())

# 3. Duplicate customer IDs
print("\n3. Duplicate customer_id:")
print(customers["customer_id"].duplicated().sum())

# 4. Actual unique customers
print("\n4. Unique actual customers:")
print(customers["customer_unique_id"].nunique())

# 5. Customer distribution by state
print("\n5. Top 10 customer states:")
print(
    customers["customer_state"]
    .value_counts()
    .head(10)
    .to_string()
)

# 6. Customer IDs versus unique customer IDs
print("\n6. Customer ID counts:")
print("Customer records:", customers["customer_id"].nunique())
print("Actual unique customers:", customers["customer_unique_id"].nunique())

print("\n" + "=" * 60)
print("SELLER DATASET ANALYSIS")
print("=" * 60)

# 7. Dataset shape
print("\n7. Dataset shape:")
print(sellers.shape)

# 8. Missing values
print("\n8. Missing values:")
print(sellers.isnull().sum().to_string())

# 9. Duplicate seller IDs
print("\n9. Duplicate seller_id:")
print(sellers["seller_id"].duplicated().sum())

# 10. Seller distribution by state
print("\n10. Top 10 seller states:")
print(
    sellers["seller_state"]
    .value_counts()
    .head(10)
    .to_string()
)

print("\n" + "=" * 60)
print("RELATIONSHIP VALIDATION")
print("=" * 60)

# 11. Orders with missing customer references
print("\n11. Orders with unknown customer IDs:")
print(
    (~orders["customer_id"].isin(customers["customer_id"])).sum()
)

# 12. Order items with missing product sellers
print("\n12. Items with unknown seller IDs:")
print(
    (~items["seller_id"].isin(sellers["seller_id"])).sum()
)

# 13. Customers who placed multiple orders
orders_per_customer = (
    orders.merge(
        customers[["customer_id", "customer_unique_id"]],
        on="customer_id",
        how="left"
    )
    .groupby("customer_unique_id")["order_id"]
    .nunique()
)

print("\n13. Actual customers with multiple orders:")
print((orders_per_customer > 1).sum())

print("\nMaximum orders by one customer:")
print(orders_per_customer.max())

print("\nCustomer and seller investigation completed.")
