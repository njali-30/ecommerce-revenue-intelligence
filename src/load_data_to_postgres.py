
import pandas as pd
from pathlib import Path
from getpass import getpass
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

# Project paths
DATA_FOLDER = Path("data/processed")

# PostgreSQL connection details
password = getpass("Enter PostgreSQL password: ")

connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username="postgres",
    password=password,
    host="localhost",
    port=5432,
    database="ecommerce_analytics"
)

engine = create_engine(connection_url)

# CSV files and their destination tables
datasets = {
    "customers": "customers_cleaned.csv",
    "products": "products_cleaned.csv",
    "sellers": "sellers_cleaned.csv",
    "geolocation_by_zip": "geolocation_by_zip.csv",
    "orders": "orders_cleaned.csv",
    "order_items": "order_items_cleaned.csv",
    "payments": "payments_cleaned.csv",
    "reviews": "reviews_cleaned.csv"
}

# Date columns that need conversion
date_columns = {
    "orders": [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ],
    "order_items": ["shipping_limit_date"],
    "reviews": [
        "review_creation_date",
        "review_answer_timestamp"
    ]
}

# Product attributes stored as integers in PostgreSQL
product_integer_columns = [
    "product_name_lenght",
    "product_description_lenght",
    "product_photos_qty",
    "product_weight_g",
    "product_length_cm",
    "product_height_cm",
    "product_width_cm"
]

try:
    with engine.begin() as connection:

        # Check that all destination tables are empty
        for table_name in datasets:
            count = connection.execute(
                text(f'SELECT COUNT(*) FROM "{table_name}"')
            ).scalar()

            if count != 0:
                raise ValueError(
                    f"Table '{table_name}' is not empty. "
                    "Loading stopped to prevent duplicate records."
                )

        print("\nAll destination tables are empty.")
        print("Starting data loading...\n")

        # Load each dataset
        for table_name, file_name in datasets.items():

            file_path = DATA_FOLDER / file_name

            print(f"Loading {file_name}...")

            if table_name == "reviews":
                df = pd.read_csv(
                    file_path,
                    dtype={"review_comment_title": "string"}
                )
            else:
                df = pd.read_csv(file_path)

            # Convert date columns
            if table_name in date_columns:
                for column in date_columns[table_name]:
                    df[column] = pd.to_datetime(
                        df[column],
                        errors="coerce"
                    )

            # Convert product attributes to nullable integers
            if table_name == "products":
                for column in product_integer_columns:
                    df[column] = pd.to_numeric(
                        df[column],
                        errors="coerce"
                    ).astype("Int64")

            # Convert missing values to None for PostgreSQL NULL
            df = df.astype(object).where(pd.notna(df), None)

            # Insert records into existing PostgreSQL table
            df.to_sql(
                name=table_name,
                con=connection,
                if_exists="append",
                index=False,
                chunksize=1000,
                method="multi"
            )

            print(f"Successfully loaded {len(df):,} records.")

        print("\nAll datasets loaded successfully!")

        # Verify imported row counts
        print("\nPOSTGRESQL ROW COUNT VALIDATION")
        print("=" * 45)

        for table_name in datasets:
            count = connection.execute(
                text(f'SELECT COUNT(*) FROM "{table_name}"')
            ).scalar()

            print(f"{table_name:<25} {count:>10,}")

except Exception as error:
    print("\nDATA LOADING FAILED")
    print(error)

finally:
    engine.dispose()
