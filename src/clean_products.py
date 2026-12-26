
import pandas as pd

# Load datasets
products = pd.read_csv("data/raw/olist_products_dataset.csv")

translation = pd.read_csv(
    "data/raw/product_category_name_translation.csv"
)

print("Original products shape:", products.shape)

# Merge English category translations
products = products.merge(
    translation,
    on="product_category_name",
    how="left"
)

# Create a separate analysis-friendly category column
products["category_name_english"] = (
    products["product_category_name_english"]
    .fillna(products["product_category_name"])
    .fillna("Unknown")
)

# Check missing categories
print("\nMissing original categories:",
      products["product_category_name"].isnull().sum())

print("Unknown analysis categories:",
      (products["category_name_english"] == "Unknown").sum())

# Check categories without English translations
untranslated = products[
    products["product_category_name"].notnull()
    & products["product_category_name_english"].isnull()
]["product_category_name"].unique()

print("\nCategories without English translations:")
print(untranslated)

# Remove the temporary translation column
products = products.drop(
    columns=["product_category_name_english"]
)

# Save cleaned dataset
output_path = "data/processed/products_cleaned.csv"

products.to_csv(output_path, index=False)

print("\nCleaned products shape:", products.shape)
print("Saved to:", output_path)

print("\nMissing values after cleaning:")
print(products.isnull().sum())
