
import pandas as pd

# Load reviews dataset
reviews = pd.read_csv(
    "data/raw/olist_order_reviews_dataset.csv"
)

print("Original dataset shape:", reviews.shape)

# Check missing values
print("\nMissing values:")
print(reviews.isnull().sum())

# Review score distribution
print("\nReview score distribution:")
print(reviews["review_score"].value_counts().sort_index())

# Check invalid review scores
print("\nInvalid review scores:",
      (~reviews["review_score"].between(1, 5)).sum())

# Check duplicate review IDs
print("\nDuplicate review IDs:",
      reviews["review_id"].duplicated().sum())

# Check orders with multiple review records
reviews_per_order = reviews.groupby("order_id").size()

print("\nOrders with multiple review records:",
      (reviews_per_order > 1).sum())

# Create a flag for missing review comments
reviews["has_review_comment"] = (
    reviews["review_comment_message"].notnull()
)

# Convert review timestamps
date_columns = [
    "review_creation_date",
    "review_answer_timestamp"
]

for column in date_columns:
    reviews[column] = pd.to_datetime(
        reviews[column],
        errors="coerce"
    )

# Save cleaned dataset
output_path = "data/processed/reviews_cleaned.csv"

reviews.to_csv(output_path, index=False)

print("\nCleaned dataset shape:", reviews.shape)
print("Saved to:", output_path)

print("\nReview comment availability:")
print(reviews["has_review_comment"].value_counts())


# Additional review relationship validation

print("\n" + "=" * 50)
print("REVIEW DUPLICATE INVESTIGATION")
print("=" * 50)

# Number of distinct orders with multiple reviews
print(
    "\nDistinct orders with multiple reviews:",
    reviews.groupby("order_id").size().gt(1).sum()
)

# Number of review records belonging to those orders
multiple_review_orders = (
    reviews.groupby("order_id")
    .filter(lambda group: len(group) > 1)
)

print(
    "Review records belonging to these orders:",
    len(multiple_review_orders)
)

# Distinct review IDs
print(
    "\nUnique review IDs:",
    reviews["review_id"].nunique()
)

# Review IDs appearing more than once
duplicate_review_ids = (
    reviews["review_id"].value_counts()
)

print(
    "Review IDs appearing more than once:",
    (duplicate_review_ids > 1).sum()
)