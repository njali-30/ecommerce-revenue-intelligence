
import pandas as pd

# Load cleaned datasets
orders = pd.read_csv("data/processed/orders_cleaned.csv")
reviews = pd.read_csv("data/processed/reviews_cleaned.csv")

# Convert dates
orders["order_delivered_customer_date"] = pd.to_datetime(
    orders["order_delivered_customer_date"],
    errors="coerce"
)

orders["order_estimated_delivery_date"] = pd.to_datetime(
    orders["order_estimated_delivery_date"],
    errors="coerce"
)

# Keep delivered orders with valid delivery dates
delivery_data = orders[
    (orders["order_status"] == "delivered")
    & orders["order_delivered_customer_date"].notna()
    & orders["order_estimated_delivery_date"].notna()
].copy()

# Calculate delivery delay in days
delivery_data["delay_days"] = (
    delivery_data["order_delivered_customer_date"]
    - delivery_data["order_estimated_delivery_date"]
).dt.total_seconds() / 86400

# Classify delivery performance
delivery_data["delivery_category"] = (
    delivery_data["delay_days"]
    .apply(lambda days: "Late" if days > 0 else "On-time or Early")
)

# Join reviews to delivery information
review_analysis = reviews.merge(
    delivery_data[
        ["order_id", "delivery_category", "delay_days"]
    ],
    on="order_id",
    how="inner",
    validate="many_to_one"
)

# Analyze review scores
score_analysis = (
    review_analysis.groupby("delivery_category")
    .agg(
        review_records=("review_id", "count"),
        average_review_score=("review_score", "mean"),
        one_star_reviews=(
            "review_score",
            lambda scores: (scores == 1).sum()
        ),
        five_star_reviews=(
            "review_score",
            lambda scores: (scores == 5).sum()
        )
    )
    .reset_index()
)

print("=" * 65)
print("CUSTOMER SATISFACTION BY DELIVERY PERFORMANCE")
print("=" * 65)

print(score_analysis.to_string(index=False))

# Review score distribution
distribution = (
    review_analysis.groupby(
        ["delivery_category", "review_score"]
    )
    .size()
    .reset_index(name="review_count")
)

print("\n" + "=" * 65)
print("REVIEW SCORE DISTRIBUTION")
print("=" * 65)

print(distribution.to_string(index=False))

# Save reports
score_analysis.to_csv(
    "reports/review_satisfaction_by_delivery.csv",
    index=False
)

distribution.to_csv(
    "reports/review_score_distribution.csv",
    index=False
)

print("\nReview analysis saved successfully.")
