import pandas as pd
from pathlib import Path


# =========================================================
# PROJECT PATH
# =========================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATASET_PATH = PROJECT_ROOT / "Dataset" / "raw" / "online_retail.csv"


# =========================================================
# LOAD DATASET
# =========================================================

print("=" * 70)
print("SHOPPER SPECTRUM - DATA QUALITY CHECK")
print("=" * 70)

print("\nLoading dataset...")

df = pd.read_csv(DATASET_PATH)


# =========================================================
# 1. DATASET SIZE
# =========================================================

print("\n" + "=" * 70)
print("1. DATASET SIZE")
print("=" * 70)

print(f"Rows    : {len(df):,}")
print(f"Columns : {len(df.columns)}")


# =========================================================
# 2. MISSING VALUES
# =========================================================

print("\n" + "=" * 70)
print("2. MISSING VALUES")
print("=" * 70)

missing = df.isnull().sum()

print(missing)


# =========================================================
# 3. DUPLICATE ROWS
# =========================================================

print("\n" + "=" * 70)
print("3. DUPLICATE ROWS")
print("=" * 70)

duplicates = df.duplicated().sum()

print(f"Duplicate rows: {duplicates:,}")


# =========================================================
# 4. NEGATIVE QUANTITIES
# =========================================================

print("\n" + "=" * 70)
print("4. NEGATIVE QUANTITIES")
print("=" * 70)

negative_quantity = (df["Quantity"] < 0).sum()

print(f"Negative quantity rows: {negative_quantity:,}")


# =========================================================
# 5. ZERO QUANTITY
# =========================================================

print("\n" + "=" * 70)
print("5. ZERO QUANTITY")
print("=" * 70)

zero_quantity = (df["Quantity"] == 0).sum()

print(f"Zero quantity rows: {zero_quantity:,}")


# =========================================================
# 6. NEGATIVE UNIT PRICE
# =========================================================

print("\n" + "=" * 70)
print("6. NEGATIVE UNIT PRICE")
print("=" * 70)

negative_price = (df["UnitPrice"] < 0).sum()

print(f"Negative UnitPrice rows: {negative_price:,}")


# =========================================================
# 7. ZERO UNIT PRICE
# =========================================================

print("\n" + "=" * 70)
print("7. ZERO UNIT PRICE")
print("=" * 70)

zero_price = (df["UnitPrice"] == 0).sum()

print(f"Zero UnitPrice rows: {zero_price:,}")


# =========================================================
# 8. CANCELLED INVOICES
# =========================================================

print("\n" + "=" * 70)
print("8. CANCELLED INVOICES")
print("=" * 70)

cancelled_invoices = df["InvoiceNo"].astype(str).str.startswith("C").sum()

print(f"Cancelled invoice rows: {cancelled_invoices:,}")


# =========================================================
# 9. VALID CUSTOMER IDs
# =========================================================

print("\n" + "=" * 70)
print("9. CUSTOMER INFORMATION")
print("=" * 70)

customers_with_id = df["CustomerID"].notna().sum()

unique_customers = df["CustomerID"].nunique()

print(f"Rows with CustomerID : {customers_with_id:,}")
print(f"Unique CustomerIDs   : {unique_customers:,}")


# =========================================================
# 10. PRODUCTS
# =========================================================

print("\n" + "=" * 70)
print("10. PRODUCT INFORMATION")
print("=" * 70)

unique_products = df["StockCode"].nunique()

print(f"Unique StockCodes: {unique_products:,}")


# =========================================================
# 11. COUNTRIES
# =========================================================

print("\n" + "=" * 70)
print("11. COUNTRY INFORMATION")
print("=" * 70)

unique_countries = df["Country"].nunique()

print(f"Unique countries: {unique_countries}")

print("\nTop 10 countries:")

print(df["Country"].value_counts().head(10))


# =========================================================
# 12. DATE INFORMATION
# =========================================================

print("\n" + "=" * 70)
print("12. DATE INFORMATION")
print("=" * 70)

df["InvoiceDate"] = pd.to_datetime(
    df["InvoiceDate"],
    errors="coerce"
)

print(f"Minimum InvoiceDate: {df['InvoiceDate'].min()}")
print(f"Maximum InvoiceDate: {df['InvoiceDate'].max()}")


# =========================================================
# 13. DESCRIPTION MISSING VALUES
# =========================================================

print("\n" + "=" * 70)
print("13. PRODUCT DESCRIPTION")
print("=" * 70)

missing_description = df["Description"].isna().sum()

print(f"Missing descriptions: {missing_description:,}")


# =========================================================
# 14. TOTAL SALES
# =========================================================

print("\n" + "=" * 70)
print("14. SALES INFORMATION")
print("=" * 70)

df["TotalAmount"] = df["Quantity"] * df["UnitPrice"]

print(f"Total transaction value: {df['TotalAmount'].sum():,.2f}")

print(f"Minimum transaction value: {df['TotalAmount'].min():,.2f}")

print(f"Maximum transaction value: {df['TotalAmount'].max():,.2f}")


# =========================================================
# COMPLETED
# =========================================================

print("\n" + "=" * 70)
print("DATA QUALITY CHECK COMPLETED")
print("=" * 70)