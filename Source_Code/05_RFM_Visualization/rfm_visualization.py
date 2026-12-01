import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


# =========================================================
# PROJECT PATHS
# =========================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_PATH = (
    PROJECT_ROOT
    / "Dataset"
    / "processed"
    / "customer_rfm.csv"
)

OUTPUT_DIR = (
    PROJECT_ROOT
    / "Visualizations"
    / "Customer_Segmentation"
)

OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True
)


# =========================================================
# LOAD RFM DATA
# =========================================================

print("=" * 70)
print("SHOPPER SPECTRUM - RFM VISUALIZATION")
print("=" * 70)

rfm = pd.read_csv(INPUT_PATH)

print(f"\nCustomers loaded: {len(rfm):,}")


# =========================================================
# 1. RECENCY DISTRIBUTION
# =========================================================

plt.figure(figsize=(10, 6))

plt.hist(
    rfm["Recency"],
    bins=30
)

plt.title("Customer Recency Distribution")
plt.xlabel("Recency (Days)")
plt.ylabel("Number of Customers")

plt.tight_layout()

recency_path = OUTPUT_DIR / "01_recency_distribution.png"

plt.savefig(
    recency_path,
    dpi=300
)

plt.close()

print(f"\nSaved: {recency_path}")


# =========================================================
# 2. FREQUENCY DISTRIBUTION
# =========================================================

plt.figure(figsize=(10, 6))

plt.hist(
    rfm["Frequency"],
    bins=30
)

plt.title("Customer Frequency Distribution")
plt.xlabel("Number of Purchases")
plt.ylabel("Number of Customers")

plt.tight_layout()

frequency_path = OUTPUT_DIR / "02_frequency_distribution.png"

plt.savefig(
    frequency_path,
    dpi=300
)

plt.close()

print(f"Saved: {frequency_path}")


# =========================================================
# 3. MONETARY DISTRIBUTION
# =========================================================

plt.figure(figsize=(10, 6))

plt.hist(
    rfm["Monetary"],
    bins=30
)

plt.title("Customer Monetary Distribution")
plt.xlabel("Total Spending")
plt.ylabel("Number of Customers")

plt.tight_layout()

monetary_path = OUTPUT_DIR / "03_monetary_distribution.png"

plt.savefig(
    monetary_path,
    dpi=300
)

plt.close()

print(f"Saved: {monetary_path}")


# =========================================================
# 4. RFM BOX PLOTS
# =========================================================

figures = {
    "Recency": "04_recency_boxplot.png",
    "Frequency": "05_frequency_boxplot.png",
    "Monetary": "06_monetary_boxplot.png"
}

for column, filename in figures.items():

    plt.figure(figsize=(10, 5))

    plt.boxplot(
        rfm[column],
        vert=False
    )

    plt.title(f"{column} Box Plot")
    plt.xlabel(column)

    plt.tight_layout()

    output_path = OUTPUT_DIR / filename

    plt.savefig(
        output_path,
        dpi=300
    )

    plt.close()

    print(f"Saved: {output_path}")


# =========================================================
# SUMMARY
# =========================================================

print("\n" + "=" * 70)
print("RFM VISUALIZATION COMPLETED")
print("=" * 70)

print("\nGenerated visualizations:")

for file in sorted(OUTPUT_DIR.glob("*.png")):
    print(f"- {file.name}")