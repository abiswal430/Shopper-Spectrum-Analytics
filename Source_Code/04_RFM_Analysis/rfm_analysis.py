import pandas as pd
from pathlib import Path


# =========================================================
# PROJECT PATHS
# =========================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_PATH = (
    PROJECT_ROOT
    / "Dataset"
    / "processed"
    / "cleaned_online_retail.csv"
)

OUTPUT_DIR = (
    PROJECT_ROOT
    / "Dataset"
    / "processed"
)

OUTPUT_PATH = (
    OUTPUT_DIR
    / "customer_rfm.csv"
)


# =========================================================
# LOAD CLEANED DATA
# =========================================================

print("=" * 70)
print("SHOPPER SPECTRUM - RFM ANALYSIS")
print("=" * 70)

print("\nLoading cleaned dataset...")

df = pd.read_csv(
    INPUT_PATH,
    parse_dates=["InvoiceDate"]
)

print(f"Transaction rows loaded: {len(df):,}")


# =========================================================
# DETERMINE REFERENCE DATE
# =========================================================

latest_date = df["InvoiceDate"].max()

reference_date = latest_date + pd.Timedelta(days=1)

print("\n" + "=" * 70)
print("REFERENCE DATE")
print("=" * 70)

print(f"Latest transaction date : {latest_date}")
print(f"Reference date          : {reference_date}")


# =========================================================
# CREATE RFM FEATURES
# =========================================================

rfm = (
    df.groupby("CustomerID")
    .agg(
        Recency=(
            "InvoiceDate",
            lambda x: (reference_date - x.max()).days
        ),
        Frequency=(
            "InvoiceNo",
            "nunique"
        ),
        Monetary=(
            "TotalAmount",
            "sum"
        )
    )
    .reset_index()
)


# =========================================================
# DISPLAY BASIC INFORMATION
# =========================================================

print("\n" + "=" * 70)
print("RFM DATASET")
print("=" * 70)

print(f"Number of customers: {len(rfm):,}")

print("\nColumns:")

for column in rfm.columns:
    print(f"- {column}")


# =========================================================
# RFM SUMMARY
# =========================================================

print("\n" + "=" * 70)
print("RFM SUMMARY")
print("=" * 70)

print(rfm[["Recency", "Frequency", "Monetary"]].describe())


# =========================================================
# CHECK FOR INVALID VALUES
# =========================================================

print("\n" + "=" * 70)
print("RFM DATA QUALITY CHECK")
print("=" * 70)

print(
    f"Missing Recency values   : {rfm['Recency'].isna().sum()}"
)

print(
    f"Missing Frequency values : {rfm['Frequency'].isna().sum()}"
)

print(
    f"Missing Monetary values  : {rfm['Monetary'].isna().sum()}"
)

print(
    f"Non-positive Recency     : {(rfm['Recency'] <= 0).sum()}"
)

print(
    f"Non-positive Frequency   : {(rfm['Frequency'] <= 0).sum()}"
)

print(
    f"Non-positive Monetary    : {(rfm['Monetary'] <= 0).sum()}"
)


# =========================================================
# SAVE RFM DATASET
# =========================================================

OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True
)

rfm.to_csv(
    OUTPUT_PATH,
    index=False
)


# =========================================================
# DISPLAY SAMPLE
# =========================================================

print("\n" + "=" * 70)
print("SAMPLE CUSTOMER RFM RECORDS")
print("=" * 70)

print(rfm.head(10))


# =========================================================
# COMPLETED
# =========================================================

print("\n" + "=" * 70)
print("RFM ANALYSIS COMPLETED SUCCESSFULLY")
print("=" * 70)

print("\nSaved to:")
print(OUTPUT_PATH)