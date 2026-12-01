import pandas as pd
from pathlib import Path


# ---------------------------------------------------------
# PROJECT PATH
# ---------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATASET_PATH = PROJECT_ROOT / "Dataset" / "raw" / "online_retail.csv"


# ---------------------------------------------------------
# LOAD DATASET
# ---------------------------------------------------------

print("=" * 70)
print("SHOPPER SPECTRUM - DATASET INSPECTION")
print("=" * 70)

print("\nDataset path:")
print(DATASET_PATH)

print("\nLoading dataset...")

df = pd.read_csv(DATASET_PATH)


# ---------------------------------------------------------
# BASIC INFORMATION
# ---------------------------------------------------------

print("\n" + "=" * 70)
print("1. DATASET SHAPE")
print("=" * 70)

print(f"Rows    : {df.shape[0]}")
print(f"Columns : {df.shape[1]}")


print("\n" + "=" * 70)
print("2. COLUMN NAMES")
print("=" * 70)

for column in df.columns:
    print(column)


print("\n" + "=" * 70)
print("3. FIRST 5 ROWS")
print("=" * 70)

print(df.head())


print("\n" + "=" * 70)
print("4. DATA TYPES")
print("=" * 70)

print(df.dtypes)


print("\n" + "=" * 70)
print("5. MISSING VALUES")
print("=" * 70)

missing_values = df.isnull().sum()

print(missing_values)


print("\n" + "=" * 70)
print("6. DUPLICATE ROWS")
print("=" * 70)

duplicate_count = df.duplicated().sum()

print(f"Duplicate rows: {duplicate_count}")


print("\n" + "=" * 70)
print("7. BASIC STATISTICS")
print("=" * 70)

print(df.describe(include="all"))


print("\n" + "=" * 70)
print("8. DATASET INFORMATION")
print("=" * 70)

df.info()


print("\n" + "=" * 70)
print("DATASET INSPECTION COMPLETED")
print("=" * 70)