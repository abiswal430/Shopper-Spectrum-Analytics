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
    / "customer_segments.csv"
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
# LOAD DATA
# =========================================================

print("=" * 70)
print("SHOPPER SPECTRUM - CUSTOMER SEGMENT PROFILING")
print("=" * 70)

df = pd.read_csv(INPUT_PATH)

print(f"\nCustomers loaded: {len(df):,}")


# =========================================================
# CLUSTER SUMMARY
# =========================================================

summary = (
    df.groupby("Cluster")
    .agg(
        Customers=("CustomerID", "count"),
        Recency=("Recency", "mean"),
        Frequency=("Frequency", "mean"),
        Monetary=("Monetary", "mean")
    )
    .round(2)
)

print("\n" + "=" * 70)
print("CUSTOMER SEGMENT PROFILE")
print("=" * 70)

print(summary)


# =========================================================
# ASSIGN BUSINESS LABELS
# =========================================================

labels = {}

for cluster in summary.index:

    recency = summary.loc[cluster, "Recency"]
    frequency = summary.loc[cluster, "Frequency"]
    monetary = summary.loc[cluster, "Monetary"]

    if (
        recency <= summary["Recency"].median()
        and frequency >= summary["Frequency"].median()
        and monetary >= summary["Monetary"].median()
    ):
        labels[cluster] = "High-Value / Loyal Customers"
    else:
        labels[cluster] = "Low-Engagement / At-Risk Customers"


df["Segment"] = df["Cluster"].map(labels)

summary["Segment"] = summary.index.map(labels)

print("\n" + "=" * 70)
print("BUSINESS SEGMENT LABELS")
print("=" * 70)

print(summary)


# =========================================================
# SAVE UPDATED CUSTOMER SEGMENTS
# =========================================================

OUTPUT_DATA_PATH = (
    PROJECT_ROOT
    / "Dataset"
    / "processed"
    / "customer_segments.csv"
)

df.to_csv(
    OUTPUT_DATA_PATH,
    index=False
)

print(
    f"\nUpdated dataset saved to:\n"
    f"{OUTPUT_DATA_PATH}"
)


# =========================================================
# 1. RFM COMPARISON
# =========================================================

plot_data = summary[
    ["Recency", "Frequency", "Monetary"]
]

# Normalize values only for visual comparison
normalized = (
    plot_data
    / plot_data.max()
)

normalized.plot(
    kind="bar",
    figsize=(11, 6)
)

plt.title("Normalized RFM Comparison Across Customer Segments")
plt.xlabel("Customer Cluster")
plt.ylabel("Normalized Value")

plt.xticks(
    rotation=0
)

plt.tight_layout()

rfm_plot_path = (
    OUTPUT_DIR
    / "10_cluster_rfm_comparison.png"
)

plt.savefig(
    rfm_plot_path,
    dpi=300
)

plt.close()

print(
    f"Saved: {rfm_plot_path}"
)


# =========================================================
# 2. CUSTOMER SEGMENT PROFILE
# =========================================================

plt.figure(figsize=(10, 6))

summary["Customers"].plot(
    kind="bar"
)

plt.title("Customer Segment Size")
plt.xlabel("Customer Cluster")
plt.ylabel("Number of Customers")

plt.xticks(
    rotation=0
)

plt.tight_layout()

segment_plot_path = (
    OUTPUT_DIR
    / "11_customer_segment_size.png"
)

plt.savefig(
    segment_plot_path,
    dpi=300
)

plt.close()

print(
    f"Saved: {segment_plot_path}"
)


# =========================================================
# FINAL SUMMARY
# =========================================================

print("\n" + "=" * 70)
print("CUSTOMER SEGMENT PROFILING COMPLETED")
print("=" * 70)

for cluster, row in summary.iterrows():

    print(
        f"\nCluster {cluster}: "
        f"{row['Segment']}"
    )

    print(
        f"Customers : {int(row['Customers']):,}"
    )

    print(
        f"Recency   : {row['Recency']:.2f} days"
    )

    print(
        f"Frequency : {row['Frequency']:.2f}"
    )

    print(
        f"Monetary  : ₹{row['Monetary']:,.2f}"
    )