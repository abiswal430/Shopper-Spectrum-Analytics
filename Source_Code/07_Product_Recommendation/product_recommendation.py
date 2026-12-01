import pandas as pd
import numpy as np

from pathlib import Path
from sklearn.metrics.pairwise import cosine_similarity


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

OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True
)

SIMILARITY_PATH = (
    OUTPUT_DIR
    / "product_similarity.csv"
)


# =========================================================
# LOAD DATA
# =========================================================

print("=" * 70)
print("SHOPPER SPECTRUM - PRODUCT RECOMMENDATION SYSTEM")
print("=" * 70)

print("\nLoading cleaned transaction data...")

df = pd.read_csv(
    INPUT_PATH
)

print(f"Transaction rows: {len(df):,}")


# =========================================================
# PREPARE PRODUCT INFORMATION
# =========================================================

df["Description"] = (
    df["Description"]
    .astype(str)
    .str.strip()
)

df["StockCode"] = (
    df["StockCode"]
    .astype(str)
    .str.strip()
)


# =========================================================
# CUSTOMER-PRODUCT PURCHASE MATRIX
# =========================================================

print("\nCreating customer-product purchase matrix...")

customer_product = pd.crosstab(
    df["CustomerID"],
    df["StockCode"]
)

print(
    f"Customers : {customer_product.shape[0]:,}"
)

print(
    f"Products  : {customer_product.shape[1]:,}"
)


# =========================================================
# BINARY PURCHASE MATRIX
# =========================================================

print("\nConverting purchase counts to binary values...")

customer_product_binary = (
    customer_product > 0
).astype(int)


# =========================================================
# PRODUCT-PRODUCT SIMILARITY
# =========================================================

print("\nCalculating product similarity...")

product_similarity = cosine_similarity(
    customer_product_binary.T
)

print(
    f"Similarity matrix shape: "
    f"{product_similarity.shape}"
)


# =========================================================
# SAVE SIMILARITY MATRIX
# =========================================================

product_codes = (
    customer_product_binary.columns
)

similarity_df = pd.DataFrame(
    product_similarity,
    index=product_codes,
    columns=product_codes
)

similarity_df.to_csv(
    SIMILARITY_PATH
)

print(
    f"\nSimilarity matrix saved to:"
)

print(
    SIMILARITY_PATH
)


# =========================================================
# PRODUCT DESCRIPTIONS
# =========================================================

product_info = (
    df[
        ["StockCode", "Description"]
    ]
    .drop_duplicates(
        subset=["StockCode"]
    )
    .set_index("StockCode")
)


# =========================================================
# RECOMMENDATION FUNCTION
# =========================================================

def recommend_products(
    stock_code,
    number_of_recommendations=5
):

    stock_code = str(stock_code)

    if stock_code not in similarity_df.index:

        return pd.DataFrame(
            columns=[
                "StockCode",
                "Description",
                "SimilarityScore"
            ]
        )

    similarity_scores = (
        similarity_df[
            stock_code
        ]
        .drop(
            labels=stock_code
        )
        .sort_values(
            ascending=False
        )
        .head(
            number_of_recommendations
        )
    )

    recommendations = []

    for code, score in similarity_scores.items():

        description = (
            product_info.loc[code, "Description"]
            if code in product_info.index
            else "Unknown Product"
        )

        recommendations.append(
            {
                "StockCode": code,
                "Description": description,
                "SimilarityScore": round(
                    float(score),
                    4
                )
            }
        )

    return pd.DataFrame(
        recommendations
    )


# =========================================================
# DEMONSTRATION
# =========================================================

print("\n" + "=" * 70)
print("SAMPLE PRODUCT RECOMMENDATIONS")
print("=" * 70)


sample_product = (
    customer_product_binary
    .columns[0]
)

print(
    f"\nInput Product StockCode: "
    f"{sample_product}"
)

if sample_product in product_info.index:

    print(
        f"Description: "
        f"{product_info.loc[sample_product, 'Description']}"
    )


recommendations = recommend_products(
    sample_product,
    number_of_recommendations=5
)

print("\nRecommended Products:")

print(
    recommendations.to_string(
        index=False
    )
)


# =========================================================
# COMPLETED
# =========================================================

print("\n" + "=" * 70)
print("PRODUCT RECOMMENDATION SYSTEM COMPLETED")
print("=" * 70)