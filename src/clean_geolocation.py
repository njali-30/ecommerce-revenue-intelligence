
import pandas as pd

# Load original geolocation dataset
input_path = "data/raw/olist_geolocation_dataset.csv"
output_path = "data/processed/geolocation_by_zip.csv"

geo = pd.read_csv(input_path)

print("Original records:", len(geo))

# Remove only exact duplicate rows
geo_cleaned = geo.drop_duplicates().copy()

print("Records after removing exact duplicates:", len(geo_cleaned))

# Check city and state consistency
city_counts = (
    geo_cleaned.groupby("geolocation_zip_code_prefix")
    ["geolocation_city"]
    .nunique()
)

state_counts = (
    geo_cleaned.groupby("geolocation_zip_code_prefix")
    ["geolocation_state"]
    .nunique()
)

print("\nPostal prefixes associated with multiple cities:",
      (city_counts > 1).sum())

print("Postal prefixes associated with multiple states:",
      (state_counts > 1).sum())

# Count occurrences of each location combination
location_counts = (
    geo_cleaned
    .groupby([
        "geolocation_zip_code_prefix",
        "geolocation_city",
        "geolocation_state"
    ])
    .size()
    .reset_index(name="record_count")
)

# Select the most frequently occurring location
location_counts = location_counts.sort_values(
    ["geolocation_zip_code_prefix", "record_count"],
    ascending=[True, False]
)

geo_by_zip = (
    location_counts
    .drop_duplicates(
        subset=["geolocation_zip_code_prefix"]
    )
    .copy()
)

# Rename columns
geo_by_zip = geo_by_zip.rename(columns={
    "geolocation_zip_code_prefix": "zip_code_prefix",
    "geolocation_city": "city",
    "geolocation_state": "state"
})

# Add ambiguity flags
geo_by_zip["has_multiple_cities"] = (
    geo_by_zip["zip_code_prefix"].isin(
        city_counts[city_counts > 1].index
    )
)

geo_by_zip["has_multiple_states"] = (
    geo_by_zip["zip_code_prefix"].isin(
        state_counts[state_counts > 1].index
    )
)

# Calculate average coordinates
geo_coordinates = (
    geo_cleaned
    .groupby("geolocation_zip_code_prefix")
    .agg(
        latitude=("geolocation_lat", "mean"),
        longitude=("geolocation_lng", "mean")
    )
    .reset_index()
    .rename(columns={
        "geolocation_zip_code_prefix": "zip_code_prefix"
    })
)

# Combine location and coordinate information
geo_by_zip = geo_by_zip.merge(
    geo_coordinates,
    on="zip_code_prefix",
    how="left"
)

# Keep required columns
geo_by_zip = geo_by_zip[
    [
        "zip_code_prefix",
        "latitude",
        "longitude",
        "city",
        "state",
        "has_multiple_cities",
        "has_multiple_states"
    ]
]

# Final validation
print("\nCleaned dataset shape:", geo_by_zip.shape)
print("Duplicate postal codes:",
      geo_by_zip["zip_code_prefix"].duplicated().sum())

print("Missing values:", geo_by_zip.isnull().sum().sum())

print("\nAmbiguous city prefixes:",
      geo_by_zip["has_multiple_cities"].sum())

print("Ambiguous state prefixes:",
      geo_by_zip["has_multiple_states"].sum())

# Save cleaned dataset
geo_by_zip.to_csv(output_path, index=False)

print("\nGeolocation cleaning completed.")
print("Saved to:", output_path)
