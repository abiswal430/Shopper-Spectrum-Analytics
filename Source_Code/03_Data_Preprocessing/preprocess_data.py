import pandas as pd
from pathlib import Path


# =========================================================
# PROJECT PATHS
# =========================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

RAW_DATA_PATH = (
    PROJECT_ROOT
    / "Dataset"
    / "raw"
    / "online_retail.csv"
)

PROCESSED_DIR = (
    PROJECT_ROOT
    / "Dataset"
    / "processed"
)

PROCESSED_DATA_PATH = (
    PROCESSED_DIR
    / "cleaned_online_retail.csv"
)


# =========================================================
# LOAD RAW DATA
# =========================================================

print("=" * 70)
print("SHOPPER SPECTRUM - DATA PREPROCESSING")
print("=" * 70)

print("\nLoading raw dataset...")

df = pd.read_csv(RAW_DATA_PATH)

print(f"Original rows: {len(df):,}")


# =========================================================
# CREATE A COPY
# =========================================================

cleaned_df = df.copy()


# =========================================================
# 1. REMOVE EXACT DUPLICATES
# =========================================================

before = len(cleaned_df)

cleaned_df = cleaned_df.drop_duplicates()

after = len(cleaned_df)

print("\n1. Duplicate removal")
print(f"Rows removed: {before - after:,}")
print(f"Rows remaining: {after:,}")


# =========================================================
# 2. REMOVE MISSING CUSTOMER IDs
# =========================================================

before = len(cleaned_df)

cleaned_df = cleaned_df.dropna(subset=["CustomerID"])

after = len(cleaned_df)

print("\n2. Missing CustomerID removal")
print(f"Rows removed: {before - after:,}")
print(f"Rows remaining: {after:,}")


# =========================================================
# 3. REMOVE MISSING PRODUCT DESCRIPTIONS
# =========================================================

before = len(cleaned_df)

cleaned_df = cleaned_df.dropna(subset=["Description"])

after = len(cleaned_df)

print("\n3. Missing Description removal")
print(f"Rows removed: {before - after:,}")
print(f"Rows remaining: {after:,}")


# =========================================================
# 4. REMOVE CANCELLED TRANSACTIONS
# =========================================================

before = len(cleaned_df)

cleaned_df = cleaned_df[
    ~cleaned_df["InvoiceNo"].astype(str).str.startswith("C")
]

after = len(cleaned_df)

print("\n4. Cancelled transaction removal")
print(f"Rows removed: {before - after:,}")
print(f"Rows remaining: {after:,}")


# =========================================================
# 5. KEEP POSITIVE QUANTITIES
# =========================================================

before = len(cleaned_df)

cleaned_df = cleaned_df[
    cleaned_df["Quantity"] > 0
]

after = len(cleaned_df)

print("\n5. Non-positive quantity removal")
print(f"Rows removed: {before - after:,}")
print(f"Rows remaining: {after:,}")


# =========================================================
# 6. KEEP POSITIVE UNIT PRICES
# =========================================================

before = len(cleaned_df)

cleaned_df = cleaned_df[
    cleaned_df["UnitPrice"] > 0
]

after = len(cleaned_df)

print("\n6. Non-positive UnitPrice removal")
print(f"Rows removed: {before - after:,}")
print(f"Rows remaining: {after:,}")


# =========================================================
# 7. CONVERT DATA TYPES
# =========================================================

cleaned_df["InvoiceDate"] = pd.to_datetime(
    cleaned_df["InvoiceDate"],
    errors="coerce"
)

cleaned_df["CustomerID"] = (
    cleaned_df["CustomerID"]
    .astype(int)
)


# =========================================================
# 8. CREATE TOTAL AMOUNT
# =========================================================

cleaned_df["TotalAmount"] = (
    cleaned_df["Quantity"]
    * cleaned_df["UnitPrice"]
)


# =========================================================
# 9. REMOVE INVALID DATES
# =========================================================

before = len(cleaned_df)

cleaned_df = cleaned_df.dropna(
    subset=["InvoiceDate"]
)

after = len(cleaned_df)

print("\n7. Invalid date removal")
print(f"Rows removed: {before - after:,}")
print(f"Rows remaining: {after:,}")


# =========================================================
# CREATE PROCESSED DIRECTORY
# =========================================================

PROCESSED_DIR.mkdir(
    parents=True,
    exist_ok=True
)


# =========================================================
# SAVE CLEANED DATASET
# =========================================================

cleaned_df.to_csv(
    PROCESSED_DATA_PATH,
    index=False
)


# =========================================================
# FINAL SUMMARY
# =========================================================

print("\n" + "=" * 70)
print("FINAL CLEANED DATASET")
print("=" * 70)

print(f"Rows    : {len(cleaned_df):,}")
print(f"Columns : {len(cleaned_df.columns)}")

print(f"\nSaved to:")
print(PROCESSED_DATA_PATH)

print("\nFinal columns:")

for column in cleaned_df.columns:
    print(f"- {column}")


print("\n" + "=" * 70)
print("DATA PREPROCESSING COMPLETED SUCCESSFULLY")
print("=" * 70)