import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from pathlib import Path

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score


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
print("SHOPPER SPECTRUM - CUSTOMER CLUSTER ANALYSIS")
print("=" * 70)

print("\nLoading RFM dataset...")

rfm = pd.read_csv(INPUT_PATH)

print(f"Customers loaded: {len(rfm):,}")


# =========================================================
# SELECT RFM FEATURES
# =========================================================

features = [
    "Recency",
    "Frequency",
    "Monetary"
]

X = rfm[features].copy()


# =========================================================
# LOG TRANSFORMATION
# =========================================================

print("\nApplying log transformation...")

X_log = np.log1p(X)


# =========================================================
# STANDARDIZATION
# =========================================================

print("Standardizing RFM features...")

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X_log)


# =========================================================
# ELBOW METHOD
# =========================================================

print("\n" + "=" * 70)
print("ELBOW METHOD")
print("=" * 70)

k_values = range(2, 11)

inertia_values = []

for k in k_values:

    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    model.fit(X_scaled)

    inertia_values.append(
        model.inertia_
    )

    print(
        f"K = {k} | "
        f"Inertia = {model.inertia_:.2f}"
    )


# =========================================================
# SAVE ELBOW PLOT
# =========================================================

plt.figure(figsize=(10, 6))

plt.plot(
    list(k_values),
    inertia_values,
    marker="o"
)

plt.title("Elbow Method for Optimal Number of Clusters")
plt.xlabel("Number of Clusters (K)")
plt.ylabel("Within-Cluster Sum of Squares")

plt.xticks(
    list(k_values)
)

plt.tight_layout()

elbow_path = (
    OUTPUT_DIR
    / "07_elbow_method.png"
)

plt.savefig(
    elbow_path,
    dpi=300
)

plt.close()

print(f"\nSaved: {elbow_path}")


# =========================================================
# SILHOUETTE SCORE
# =========================================================

print("\n" + "=" * 70)
print("SILHOUETTE SCORE ANALYSIS")
print("=" * 70)

silhouette_values = []

for k in k_values:

    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    labels = model.fit_predict(X_scaled)

    score = silhouette_score(
        X_scaled,
        labels
    )

    silhouette_values.append(score)

    print(
        f"K = {k} | "
        f"Silhouette Score = {score:.4f}"
    )


# =========================================================
# SAVE SILHOUETTE PLOT
# =========================================================

plt.figure(figsize=(10, 6))

plt.plot(
    list(k_values),
    silhouette_values,
    marker="o"
)

plt.title("Silhouette Score for Different Cluster Counts")
plt.xlabel("Number of Clusters (K)")
plt.ylabel("Silhouette Score")

plt.xticks(
    list(k_values)
)

plt.tight_layout()

silhouette_path = (
    OUTPUT_DIR
    / "08_silhouette_score.png"
)

plt.savefig(
    silhouette_path,
    dpi=300
)

plt.close()

print(f"\nSaved: {silhouette_path}")


# =========================================================
# BEST K BASED ON SILHOUETTE
# =========================================================

best_index = int(
    np.argmax(silhouette_values)
)

best_k = list(k_values)[best_index]

best_score = silhouette_values[best_index]


print("\n" + "=" * 70)
print("BEST CLUSTER COUNT")
print("=" * 70)

print(
    f"Best K based on silhouette score: {best_k}"
)

print(
    f"Best silhouette score: {best_score:.4f}"
)


# =========================================================
# FINAL K-MEANS MODEL
# =========================================================

print("\nTraining final K-Means model...")

final_model = KMeans(
    n_clusters=best_k,
    random_state=42,
    n_init=10
)

rfm["Cluster"] = final_model.fit_predict(
    X_scaled
)


# =========================================================
# CLUSTER COUNTS
# =========================================================

print("\n" + "=" * 70)
print("CUSTOMER COUNT BY CLUSTER")
print("=" * 70)

cluster_counts = (
    rfm["Cluster"]
    .value_counts()
    .sort_index()
)

print(cluster_counts)


# =========================================================
# SAVE CLUSTERED DATASET
# =========================================================

clustered_data_path = (
    PROJECT_ROOT
    / "Dataset"
    / "processed"
    / "customer_segments.csv"
)

rfm.to_csv(
    clustered_data_path,
    index=False
)

print(
    f"\nSaved clustered dataset:"
)

print(
    clustered_data_path
)


# =========================================================
# CLUSTER SUMMARY
# =========================================================

print("\n" + "=" * 70)
print("CLUSTER RFM SUMMARY")
print("=" * 70)

cluster_summary = (
    rfm
    .groupby("Cluster")[features]
    .mean()
    .round(2)
)

print(cluster_summary)


# =========================================================
# SAVE CLUSTER SUMMARY
# =========================================================

summary_path = (
    PROJECT_ROOT
    / "Dataset"
    / "processed"
    / "cluster_summary.csv"
)

cluster_summary.to_csv(
    summary_path
)

print(
    f"\nSaved cluster summary:"
)

print(
    summary_path
)


# =========================================================
# CLUSTER SIZE VISUALIZATION
# =========================================================

plt.figure(figsize=(10, 6))

cluster_counts.plot(
    kind="bar"
)

plt.title("Customer Distribution Across Clusters")
plt.xlabel("Customer Cluster")
plt.ylabel("Number of Customers")

plt.xticks(
    rotation=0
)

plt.tight_layout()

cluster_plot_path = (
    OUTPUT_DIR
    / "09_cluster_distribution.png"
)

plt.savefig(
    cluster_plot_path,
    dpi=300
)

plt.close()

print(
    f"\nSaved: {cluster_plot_path}"
)


# =========================================================
# COMPLETED
# =========================================================

print("\n" + "=" * 70)
print("CUSTOMER CLUSTER ANALYSIS COMPLETED")
print("=" * 70)