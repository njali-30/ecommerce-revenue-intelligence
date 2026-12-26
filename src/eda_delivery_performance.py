
import pandas as pd
import matplotlib.pyplot as plt
import os

# Load cleaned orders
orders = pd.read_csv("data/processed/orders_cleaned.csv")

# Convert date columns
date_columns = [
    "order_purchase_timestamp",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for column in date_columns:
    orders[column] = pd.to_datetime(
        orders[column],
        errors="coerce"
    )

# Keep delivered orders
delivered = orders[
    orders["order_status"] == "delivered"
].copy()

# Keep records with both actual and estimated delivery dates
delivery_data = delivered.dropna(
    subset=[
        "order_purchase_timestamp",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ]
).copy()

# Calculate actual delivery time in days
delivery_data["actual_delivery_days"] = (
    delivery_data["order_delivered_customer_date"]
    - delivery_data["order_purchase_timestamp"]
).dt.total_seconds() / (24 * 60 * 60)

# Calculate delivery delay
# Positive = late, negative = early
delivery_data["delay_days"] = (
    delivery_data["order_delivered_customer_date"]
    - delivery_data["order_estimated_delivery_date"]
).dt.total_seconds() / (24 * 60 * 60)

# Classify delivery performance
delivery_data["delivery_status"] = delivery_data[
    "delay_days"
].apply(
    lambda days: "Late" if days > 0 else "On Time"
)

# Summary metrics
total_orders = len(delivery_data)

late_orders = (
    delivery_data["delivery_status"] == "Late"
).sum()

on_time_orders = total_orders - late_orders

late_percentage = (late_orders / total_orders) * 100

print("=" * 65)
print("DELIVERY PERFORMANCE ANALYSIS")
print("=" * 65)

print("Delivered orders with valid delivery dates:", total_orders)

print("Average actual delivery time:",
      round(delivery_data["actual_delivery_days"].mean(), 2),
      "days")

print("Median actual delivery time:",
      round(delivery_data["actual_delivery_days"].median(), 2),
      "days")

print("Late deliveries:", late_orders)

print("On-time or early deliveries:", on_time_orders)

print("Late delivery percentage:",
      round(late_percentage, 2), "%")

print("Average delay among late orders:",
      round(
          delivery_data.loc[
              delivery_data["delay_days"] > 0,
              "delay_days"
          ].mean(),
          2
      ),
      "days"
)

# Delivery status breakdown
print("\n" + "=" * 65)
print("DELIVERY STATUS BREAKDOWN")
print("=" * 65)

print(
    delivery_data["delivery_status"]
    .value_counts()
    .to_string()
)

# Save detailed results
os.makedirs("reports", exist_ok=True)

delivery_data.to_csv(
    "reports/delivery_performance.csv",
    index=False
)

# Plot delivery status
status_counts = delivery_data[
    "delivery_status"
].value_counts()

plt.figure(figsize=(8, 6))

plt.bar(
    status_counts.index,
    status_counts.values
)

plt.title("On-Time vs Late Deliveries")
plt.xlabel("Delivery Status")
plt.ylabel("Number of Orders")
plt.tight_layout()

os.makedirs("reports/figures", exist_ok=True)

plt.savefig(
    "reports/figures/delivery_status.png"
)

plt.show()

print("\nDelivery analysis saved successfully.")
