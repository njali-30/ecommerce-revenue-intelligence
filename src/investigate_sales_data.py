
import pandas as pd

# Load datasets
items = pd.read_csv("data/raw/olist_order_items_dataset.csv")
payments = pd.read_csv("data/raw/olist_order_payments_dataset.csv")

print("=" * 60)
print("ORDER ITEMS ANALYSIS")
print("=" * 60)

# 1. Dataset shape
print("\n1. Dataset shape:")
print(items.shape)

# 2. Missing values
print("\n2. Missing values:")
print(items.isnull().sum().to_string())

# 3. Duplicate composite keys
print("\n3. Duplicate order_id + order_item_id:")
print(
    items.duplicated(
        subset=["order_id", "order_item_id"]
    ).sum()
)

# 4. Price and freight summary
print("\n4. Price and freight summary:")
print(items[["price", "freight_value"]].describe())

# 5. Invalid price or freight
print("\n5. Zero or negative prices:")
print((items["price"] <= 0).sum())

print("\nNegative freight values:")
print((items["freight_value"] < 0).sum())

print("\n" + "=" * 60)
print("PAYMENTS ANALYSIS")
print("=" * 60)

# 6. Dataset shape
print("\n6. Dataset shape:")
print(payments.shape)

# 7. Missing values
print("\n7. Missing values:")
print(payments.isnull().sum().to_string())

# 8. Payment types
print("\n8. Payment type distribution:")
print(payments["payment_type"].value_counts().to_string())

# 9. Payment installments
print("\n9. Payment installments:")
print(payments["payment_installments"].describe())

# 10. Payment value
print("\n10. Payment value summary:")
print(payments["payment_value"].describe())

# 11. Invalid payment values
print("\n11. Zero or negative payment values:")
print((payments["payment_value"] <= 0).sum())

# 12. Multiple payment records per order
print("\n12. Orders with multiple payment records:")
print(payments["order_id"].duplicated().sum())

print("\nSales data investigation completed.")


# 13. Investigate payment anomalies

print("\n13. PAYMENT ANOMALY INVESTIGATION")

# A. Zero payment values
zero_payments = payments[payments["payment_value"] == 0]

print("\nZero payment records:")
print(zero_payments.to_string(index=False))

# B. Zero installments
zero_installments = payments[
    payments["payment_installments"] == 0
]

print("\nRecords with zero installments:")
print(zero_installments.to_string(index=False))

# C. Undefined payment type
undefined_payments = payments[
    payments["payment_type"] == "not_defined"
]

print("\nUndefined payment type records:")
print(undefined_payments.to_string(index=False))

# D. Actual number of orders with multiple payment records
payment_counts = payments.groupby("order_id").size()

print("\nDistinct orders with multiple payment records:")
print((payment_counts > 1).sum())

print("\nMaximum payment records for one order:")
print(payment_counts.max())

# E. Check whether all payment values are non-negative
print("\nNegative payment records:")
print((payments["payment_value"] < 0).sum())
