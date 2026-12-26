
import pandas as pd

# Load cleaned payments
payments = pd.read_csv(
    "data/processed/payments_cleaned.csv"
)

# Analyze payment methods
payment_analysis = (
    payments.groupby("payment_type")
    .agg(
        payment_records=("order_id", "count"),
        unique_orders=("order_id", "nunique"),
        total_payment_value=("payment_value", "sum"),
        average_payment_value=("payment_value", "mean")
    )
    .reset_index()
    .sort_values(
        "total_payment_value",
        ascending=False
    )
)

# Calculate percentage contribution
total_value = payment_analysis[
    "total_payment_value"
].sum()

payment_analysis["payment_value_percentage"] = (
    payment_analysis["total_payment_value"]
    / total_value
) * 100

print("=" * 70)
print("PAYMENT METHOD ANALYSIS")
print("=" * 70)

print(payment_analysis.to_string(index=False))

# Overall payment metrics
print("\n" + "=" * 70)
print("OVERALL PAYMENT METRICS")
print("=" * 70)

print("Total payment records:", len(payments))

print("Unique orders:", payments["order_id"].nunique())

print("Total payment value: R$",
      round(payments["payment_value"].sum(), 2))

print("Payment records with zero value:",
      (payments["payment_value"] == 0).sum())

# Save results
payment_analysis.to_csv(
    "reports/payment_analysis.csv",
    index=False
)

print("\nPayment analysis saved successfully.")

