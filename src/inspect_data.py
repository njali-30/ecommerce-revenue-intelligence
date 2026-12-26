
import pandas as pd
import os

# Path of raw dataset folder
DATA_PATH = "data/raw"

# Get all CSV files
files = [file for file in os.listdir(DATA_PATH) if file.endswith(".csv")]

print("TOTAL CSV FILES:", len(files))

print("\n" + "=" * 60)

# Inspect every CSV file
for file in files:

    file_path = os.path.join(DATA_PATH, file)

    df = pd.read_csv(file_path)

    print("\nFILE NAME:", file)

    # Number of rows and columns
    print("Dataset Shape:", df.shape)

    # Column names
    print("Columns:", list(df.columns))

    # Data types
    print("\nData Types:")
    print(df.dtypes)

    # Missing values
    print("\nMissing Values:")
    print(df.isnull().sum())

    # Duplicate rows
    print("\nDuplicate Rows:", df.duplicated().sum())

    print("=" * 60)
