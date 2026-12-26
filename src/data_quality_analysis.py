
import pandas as pd

DATA_PATH = "data/raw"

# Load geolocation dataset
geo = pd.read_csv(
    f"{DATA_PATH}/olist_geolocation_dataset.csv"
)

print("\n1. GEOLOCATION DATA QUALITY")
print("-" * 50)

# Total records
print("Total records:", len(geo))

# Completely identical rows
print(
    "Exact duplicate rows:",
    geo.duplicated().sum()
)

# Records with repeated postal-code prefixes
print(
    "Repeated postal-code records:",
    geo.duplicated(
        subset=["geolocation_zip_code_prefix"],
        keep=False
    ).sum()
)

# Number of unique postal-code prefixes
print(
    "Unique postal-code prefixes:",
    geo["geolocation_zip_code_prefix"].nunique()
)

# Number of unique coordinates per postal code
coordinates = (
    geo.groupby("geolocation_zip_code_prefix")
    .agg(
        unique_coordinates=(
            "geolocation_lat",
            "nunique"
        ),
        unique_longitudes=(
            "geolocation_lng",
            "nunique"
        )
    )
)

print("\nPostal codes with multiple latitudes:")
print(
    (coordinates["unique_coordinates"] > 1).sum()
)

print("\nPostal codes with multiple longitudes:")
print(
    (coordinates["unique_longitudes"] > 1).sum()
)


# Investigate transactional key uniqueness
print("\n2. TRANSACTIONAL KEY VALIDATION")
print("-" * 50)

orders = pd.read_csv(
    f"{DATA_PATH}/olist_orders_dataset.csv"
)

items = pd.read_csv(
    f"{DATA_PATH}/olist_order_items_dataset.csv"
)

customers = pd.read_csv(
    f"{DATA_PATH}/olist_customers_dataset.csv"
)

products = pd.read_csv(
    f"{DATA_PATH}/olist_products_dataset.csv"
)

print(
    "Unique order IDs:",
    orders["order_id"].nunique()
)

print(
    "Duplicate order IDs:",
    orders["order_id"].duplicated().sum()
)

print(
    "Unique customer IDs:",
    customers["customer_id"].nunique()
)

print(
    "Duplicate customer IDs:",
    customers["customer_id"].duplicated().sum()
)

print(
    "Unique product IDs:",
    products["product_id"].nunique()
)

print(
    "Duplicate product IDs:",
    products["product_id"].duplicated().sum()
)

print(
    "Duplicate order-item combinations:",
    items.duplicated(
        subset=["order_id", "order_item_id"]
    ).sum()
)


# Check whether order items have valid order IDs
print("\n3. REFERENTIAL INTEGRITY")
print("-" * 50)

orphan_items = ~items["order_id"].isin(
    orders["order_id"]
)

print(
    "Order items without matching orders:",
    orphan_items.sum()
)

orphan_customers = ~orders["customer_id"].isin(
    customers["customer_id"]
)

print(
    "Orders without matching customers:",
    orphan_customers.sum()
)

print("\nInvestigation completed.")
