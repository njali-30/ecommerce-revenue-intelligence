
import pandas as pd

# Load payments dataset
payments = pd.read_csv(
    "data/raw/olist_order_payments_dataset.csv"
)

print("Original dataset shape:", payments.shape)

# Check missing values
print("\nMissing values:")
print(payments.isnull().sum())

# Check payment types
print("\nPayment type distribution:")
print(payments["payment_type"].value_counts())

# Check payment values
print("\nPayment value statistics:")
print(payments["payment_value"].describe())

# Check zero and negative payments
print("\nZero payment values:",
      (payments["payment_value"] == 0).sum())

print("Negative payment values:",
      (payments["payment_value"] < 0).sum())

# Check zero installments
print("\nZero installments:",
      (payments["payment_installments"] == 0).sum())

# Create quality flags without deleting records
payments["is_zero_payment"] = (
    payments["payment_value"] == 0
)

payments["is_unknown_payment_type"] = (
    payments["payment_type"] == "not_defined"
)

payments["has_zero_installments"] = (
    payments["payment_installments"] == 0
)

# Save cleaned dataset
output_path = "data/processed/payments_cleaned.csv"

payments.to_csv(output_path, index=False)

print("\nCleaned dataset shape:", payments.shape)
print("Saved to:", output_path)

print("\nQuality flag summary:")
print(
    payments[
        [
            "is_zero_payment",
            "is_unknown_payment_type",
            "has_zero_installments"
        ]
    ].sum()
)
