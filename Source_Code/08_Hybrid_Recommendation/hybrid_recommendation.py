import pandas as pd
import numpy as np

from pathlib import Path


# =========================================================
# PROJECT PATHS
# =========================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

CLEANED_DATA_PATH = (
    PROJECT_ROOT
    / "Dataset"
    / "processed"
    / "cleaned_online_retail.csv"
)

SIMILARITY_PATH = (
    PROJECT_ROOT
    / "Dataset"
    / "processed"
    / "product_similarity.csv"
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

HYBRID_OUTPUT_PATH = (
    OUTPUT_DIR
    / "hybrid_product_recommendations.csv"
)


# =========================================================
# PROJECT INFORMATION
# =========================================================

print("=" * 75)
print("SHOPPER SPECTRUM - HYBRID RECOMMENDATION SYSTEM")
print("=" * 75)


# =========================================================
# LOAD CLEANED DATA
# =========================================================

print("\nLoading cleaned transaction data...")

df = pd.read_csv(
    CLEANED_DATA_PATH,
    low_memory=False
)

print(
    f"Transaction rows: {len(df):,}"
)


# =========================================================
# PREPARE PRODUCT INFORMATION
# =========================================================

print("\nPreparing product information...")

df["StockCode"] = (
    df["StockCode"]
    .astype(str)
    .str.strip()
)

df["Description"] = (
    df["Description"]
    .astype(str)
    .str.strip()
)


product_information = (
    df[
        [
            "StockCode",
            "Description"
        ]
    ]
    .drop_duplicates(
        subset=["StockCode"]
    )
)


# =========================================================
# PRODUCT POPULARITY
# =========================================================

print("\nCalculating product popularity...")

product_popularity = (
    df.groupby("StockCode")
    .agg(
        PurchaseCount=(
            "CustomerID",
            "count"
        ),
        CustomerCount=(
            "CustomerID",
            "nunique"
        ),
        QuantitySold=(
            "Quantity",
            "sum"
        ),
        SalesValue=(
            "TotalAmount",
            "sum"
        )
    )
    .reset_index()
)


# =========================================================
# NORMALIZE POPULARITY
# =========================================================

print("\nNormalizing popularity scores...")

min_popularity = (
    product_popularity["PurchaseCount"].min()
)

max_popularity = (
    product_popularity["PurchaseCount"].max()
)

if max_popularity == min_popularity:

    product_popularity["PopularityScore"] = 1.0

else:

    product_popularity["PopularityScore"] = (
        (
            product_popularity["PurchaseCount"]
            - min_popularity
        )
        /
        (
            max_popularity
            - min_popularity
        )
    )


# =========================================================
# LOAD COLLABORATIVE SIMILARITY
# =========================================================

print("\nLoading product similarity matrix...")

similarity_df = pd.read_csv(
    SIMILARITY_PATH,
    index_col=0,
    low_memory=False
)

similarity_df.index = (
    similarity_df.index
    .astype(str)
    .str.strip()
)

similarity_df.columns = (
    similarity_df.columns
    .astype(str)
    .str.strip()
)

print(
    f"Products available for similarity: "
    f"{len(similarity_df):,}"
)


# =========================================================
# CREATE POPULARITY LOOKUP
# =========================================================

popularity_lookup = (
    product_popularity
    .set_index("StockCode")[
        "PopularityScore"
    ]
    .to_dict()
)


# =========================================================
# HYBRID RECOMMENDATION FUNCTION
# =========================================================

def recommend_hybrid_products(
    stock_code,
    number_of_recommendations=5,
    similarity_weight=0.70,
    popularity_weight=0.30
):

    stock_code = str(stock_code).strip()

    # -----------------------------------------------------
    # Validate product
    # -----------------------------------------------------

    if stock_code not in similarity_df.index:

        return pd.DataFrame(
            columns=[
                "StockCode",
                "Description",
                "SimilarityScore",
                "PopularityScore",
                "HybridScore"
            ]
        )


    # -----------------------------------------------------
    # Get similarity scores
    # -----------------------------------------------------

    similarity_scores = (
        similarity_df[
            stock_code
        ]
        .drop(
            labels=stock_code
        )
    )


    # -----------------------------------------------------
    # Convert similarity index to string
    # -----------------------------------------------------

    similarity_scores.index = (
        similarity_scores.index
        .astype(str)
    )


    # -----------------------------------------------------
    # Create recommendation dataframe
    # -----------------------------------------------------

    recommendations = (
        similarity_scores
        .reset_index()
    )

    recommendations.columns = [
        "StockCode",
        "SimilarityScore"
    ]


    # -----------------------------------------------------
    # Add popularity score
    # -----------------------------------------------------

    recommendations["PopularityScore"] = (
        recommendations["StockCode"]
        .map(popularity_lookup)
        .fillna(0)
    )


    # -----------------------------------------------------
    # Calculate hybrid score
    # -----------------------------------------------------

    recommendations["HybridScore"] = (
        similarity_weight
        * recommendations["SimilarityScore"]
        +
        popularity_weight
        * recommendations["PopularityScore"]
    )


    # -----------------------------------------------------
    # Sort using hybrid score
    # -----------------------------------------------------

    recommendations = (
        recommendations
        .sort_values(
            "HybridScore",
            ascending=False
        )
        .head(
            number_of_recommendations
        )
    )


    # -----------------------------------------------------
    # Add product descriptions
    # -----------------------------------------------------

    recommendations = recommendations.merge(
        product_information,
        on="StockCode",
        how="left"
    )


    # -----------------------------------------------------
    # Arrange columns
    # -----------------------------------------------------

    recommendations = recommendations[
        [
            "StockCode",
            "Description",
            "SimilarityScore",
            "PopularityScore",
            "HybridScore"
        ]
    ]


    # -----------------------------------------------------
    # Round scores
    # -----------------------------------------------------

    recommendations[
        "SimilarityScore"
    ] = (
        recommendations[
            "SimilarityScore"
        ]
        .round(4)
    )

    recommendations[
        "PopularityScore"
    ] = (
        recommendations[
            "PopularityScore"
        ]
        .round(4)
    )

    recommendations[
        "HybridScore"
    ] = (
        recommendations[
            "HybridScore"
        ]
        .round(4)
    )


    return recommendations


# =========================================================
# SAMPLE RECOMMENDATION
# =========================================================

print("\n" + "=" * 75)
print("SAMPLE HYBRID RECOMMENDATION")
print("=" * 75)


sample_products = (
    similarity_df.index
    .tolist()
)

if len(sample_products) == 0:

    print(
        "\nNo products available "
        "in similarity matrix."
    )

else:

    sample_product = sample_products[0]

    print(
        f"\nInput Product StockCode: "
        f"{sample_product}"
    )

    selected_description = (
        product_information.loc[
            product_information["StockCode"]
            == sample_product,
            "Description"
        ]
    )

    if not selected_description.empty:

        print(
            f"Description: "
            f"{selected_description.iloc[0]}"
        )


    print("\nRecommendation Weights:")

    print(
        "Collaborative Similarity Weight : 0.70"
    )

    print(
        "Popularity Weight                : 0.30"
    )


    recommendations = recommend_hybrid_products(
        sample_product,
        number_of_recommendations=5,
        similarity_weight=0.70,
        popularity_weight=0.30
    )


    print("\nRecommended Products:")

    if recommendations.empty:

        print(
            "No recommendations available."
        )

    else:

        print(
            recommendations.to_string(
                index=False
            )
        )


# =========================================================
# SAVE SAMPLE OUTPUT
# =========================================================

if not recommendations.empty:

    recommendations.to_csv(
        HYBRID_OUTPUT_PATH,
        index=False
    )

    print(
        "\nHybrid recommendation sample saved to:"
    )

    print(
        HYBRID_OUTPUT_PATH
    )


# =========================================================
# COMPLETED
# =========================================================

print("\n" + "=" * 75)
print(
    "HYBRID RECOMMENDATION SYSTEM "
    "COMPLETED SUCCESSFULLY"
)
print("=" * 75)