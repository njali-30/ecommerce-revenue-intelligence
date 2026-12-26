
import pandas as pd

# Load cleaned datasets
orders = pd.read_csv("data/processed/orders_cleaned.csv")
customers = pd.read_csv("data/processed/customers_cleaned.csv")
geo = pd.read_csv("data/processed/geolocation_by_zip.csv")

# Add customer location to orders
sales = orders.merge(
    customers[
        ["customer_id", "customer_zip_code_prefix"]
    ],
    on="customer_id",
    how="left",
    validate="many_to_one"
)

sales = sales.merge(
    geo[
        ["zip_code_prefix", "state"]
    ],
    left_on="customer_zip_code_prefix",
    right_on="zip_code_prefix",
    how="left",
    validate="many_to_one"
)

# Create separate status flags
sales["is_canceled"] = (
    sales["order_status"] == "canceled"
)

sales["is_unavailable"] = (
    sales["order_status"] == "unavailable"
)

sales["is_canceled_or_unavailable"] = (
    sales["is_canceled"] | sales["is_unavailable"]
)

# Analyze by customer state
state_analysis = (
    sales.groupby("state", dropna=False)
    .agg(
        total_orders=("order_id", "nunique"),
        canceled_orders=("is_canceled", "sum"),
        unavailable_orders=("is_unavailable", "sum"),
        at_risk_orders=("is_canceled_or_unavailable", "sum")
    )
    .reset_index()
)

# Calculate rates
state_analysis["cancellation_rate"] = (
    state_analysis["canceled_orders"]
    / state_analysis["total_orders"]
) * 100

state_analysis["unavailable_rate"] = (
    state_analysis["unavailable_orders"]
    / state_analysis["total_orders"]
) * 100

state_analysis["at_risk_rate"] = (
    state_analysis["at_risk_orders"]
    / state_analysis["total_orders"]
) * 100

# Avoid comparisons based on very small samples
state_analysis = state_analysis[
    state_analysis["total_orders"] >= 100
]

state_analysis = state_analysis.sort_values(
    "at_risk_rate",
    ascending=False
)

print("=" * 70)
print("CANCELLATION AND UNAVAILABLE-ORDER ANALYSIS BY STATE")
print("=" * 70)

print(state_analysis.to_string(index=False))

# Overall metrics
print("\n" + "=" * 70)
print("OVERALL ORDER STATUS METRICS")
print("=" * 70)

print("Total orders:", len(sales))

print("Canceled orders:", sales["is_canceled"].sum())

print("Unavailable orders:", sales["is_unavailable"].sum())

print("Canceled or unavailable:",
      sales["is_canceled_or_unavailable"].sum())

# Save report
state_analysis.to_csv(
    "reports/cancellation_by_state.csv",
    index=False
)

print("\nCancellation analysis saved successfully.")
