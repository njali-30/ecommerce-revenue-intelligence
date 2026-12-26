
import pandas as pd
import os

# Expected missing values based on our investigation
expected_missing = {
    "orders_cleaned.csv": {
        "order_approved_at": 160,
        "order_delivered_carrier_date": 1783,
        "order_delivered_customer_date": 2965
    },

    "products_cleaned.csv": {
        "product_category_name": 610,
        "product_name_lenght": 610,
        "product_description_lenght": 610,
        "product_photos_qty": 610,
        "product_weight_g": 2,
        "product_length_cm": 2,
        "product_height_cm": 2,
        "product_width_cm": 2
    },

    "reviews_cleaned.csv": {
        "review_comment_title": 87656,
        "review_comment_message": 58247
    }
}

files = [
    "orders_cleaned.csv",
    "products_cleaned.csv",
    "customers_cleaned.csv",
    "sellers_cleaned.csv",
    "order_items_cleaned.csv",
    "payments_cleaned.csv",
    "reviews_cleaned.csv",
    "geolocation_by_zip.csv"
]

print("=" * 65)
print("PROCESSED DATASET QUALITY VALIDATION")
print("=" * 65)

all_passed = True

for file in files:

    path = os.path.join("data/processed", file)
    df = pd.read_csv(path)

    print("\nDataset:", file)
    print("Shape:", df.shape)

    expected = expected_missing.get(file, {})

    # Compare actual missing values with expected values
    unexpected_columns = []

    for column in df.columns:

        actual = df[column].isnull().sum()
        expected_count = expected.get(column, 0)

        if actual != expected_count:
            unexpected_columns.append(column)

    print("Total missing values:", df.isnull().sum().sum())

    if unexpected_columns:
        print("Unexpected missing-value counts:")
        for column in unexpected_columns:
            actual = df[column].isnull().sum()
            expected_count = expected.get(column, 0)

            if actual != expected_count:
                print(
                    f"{column}: expected {expected_count}, "
                    f"found {actual}"
                )

        print("Missing-value validation: FAILED")
        all_passed = False

    else:
        print("Missing-value validation: PASSED")

    print("Duplicate complete rows:", df.duplicated().sum())

print("\n" + "=" * 65)

if all_passed:
    print("ALL DATASETS PASSED MISSING-VALUE VALIDATION")
else:
    print("SOME DATASETS NEED FURTHER INVESTIGATION")

print("=" * 65)
