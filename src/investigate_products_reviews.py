
import pandas as pd

# Load datasets
products = pd.read_csv("data/raw/olist_products_dataset.csv")
reviews = pd.read_csv("data/raw/olist_order_reviews_dataset.csv")

print("=" * 60)
print("PRODUCTS DATASET ANALYSIS")
print("=" * 60)

# 1. Dataset shape
print("\n1. Dataset shape:")
print(products.shape)

# 2. Missing values
print("\n2. Missing values:")
print(products.isnull().sum().to_string())

# 3. Duplicate product IDs
print("\n3. Duplicate product IDs:")
print(products["product_id"].duplicated().sum())

# 4. Product category distribution
print("\n4. Top 10 product categories:")
print(
    products["product_category_name"]
    .value_counts()
    .head(10)
    .to_string()
)

print("\n" + "=" * 60)
print("REVIEWS DATASET ANALYSIS")
print("=" * 60)

# 5. Dataset shape
print("\n5. Dataset shape:")
print(reviews.shape)

# 6. Missing values
print("\n6. Missing values:")
print(reviews.isnull().sum().to_string())

# 7. Review score distribution
print("\n7. Review score distribution:")
print(reviews["review_score"].value_counts().sort_index())

# 8. Invalid review scores
print("\n8. Invalid review scores:")
print(
    (~reviews["review_score"].between(1, 5)).sum()
)

# 9. Duplicate review IDs
print("\n9. Duplicate review IDs:")
print(reviews["review_id"].duplicated().sum())

print("\nProduct and review investigation completed.")


# 10. Investigate duplicate review IDs

print("\n10. Duplicate review ID investigation:")

duplicate_reviews = reviews[
    reviews["review_id"].duplicated(keep=False)
].sort_values("review_id")

print("Total rows having duplicate review IDs:")
print(len(duplicate_reviews))

print("\nFirst 20 duplicate records:")
print(
    duplicate_reviews[
        ["review_id", "order_id", "review_score"]
    ].head(20).to_string(index=False)
)

print("\nDuplicate review ID groups:")
print(
    duplicate_reviews.groupby("review_id").agg(
        total_records=("order_id", "count"),
        unique_orders=("order_id", "nunique"),
        unique_scores=("review_score", "nunique")
    ).head(20).to_string()
)

print("\nDuplicate order IDs in reviews:")
print(reviews["order_id"].duplicated().sum())


# 11. Check whether repeated review records are identical

print("\n11. Detailed review duplicate checks")

# Check completely identical rows
print("\nCompletely identical rows:")
print(reviews.duplicated().sum())

# Check duplicate review_id + order_id combinations
print("\nDuplicate review_id and order_id combinations:")
print(
    reviews.duplicated(
        subset=["review_id", "order_id"]
    ).sum()
)

# Find orders having multiple review records
multiple_order_reviews = reviews[
    reviews["order_id"].duplicated(keep=False)
].sort_values("order_id")

print("\nOrders with multiple review records:")
print(len(multiple_order_reviews))

print("\nFirst 15 examples:")
print(
    multiple_order_reviews[
        [
            "review_id",
            "order_id",
            "review_score",
            "review_creation_date",
            "review_answer_timestamp"
        ]
    ].head(15).to_string(index=False)
)

# Check maximum number of records per review ID
review_id_counts = reviews.groupby("review_id").size()

print("\nMaximum records per review ID:")
print(review_id_counts.max())

print("\nReview ID groups with more than 2 records:")
print((review_id_counts > 2).sum())


# 12. Investigate product category translation

print("\n12. Product category translation analysis")

translations = pd.read_csv(
    "data/raw/product_category_name_translation.csv"
)

print("\nTranslation dataset shape:")
print(translations.shape)

print("\nMissing values in translations:")
print(translations.isnull().sum().to_string())

print("\nDuplicate Portuguese category names:")
print(translations["product_category_name"].duplicated().sum())

# Check missing product categories
missing_category_products = products[
    products["product_category_name"].isnull()
]

print("\nProducts with missing categories:")
print(len(missing_category_products))

# Check whether all existing categories have translations
product_categories = set(
    products["product_category_name"].dropna()
)

translated_categories = set(
    translations["product_category_name"].dropna()
)

untranslated_categories = product_categories - translated_categories

print("\nCategories without English translations:")
print(len(untranslated_categories))

print(sorted(untranslated_categories))

# Check translated category examples
print("\nSample category translations:")
print(translations.head(10).to_string(index=False))
