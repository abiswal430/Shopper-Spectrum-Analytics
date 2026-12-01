import pandas as pd
from pathlib import Path


# =========================================================
# PROJECT PATHS
# =========================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

SIMILARITY_PATH = (
    PROJECT_ROOT
    / "Dataset"
    / "processed"
    / "product_similarity.csv"
)

CLEANED_DATA_PATH = (
    PROJECT_ROOT
    / "Dataset"
    / "processed"
    / "cleaned_online_retail.csv"
)


# =========================================================
# LOAD DATA
# =========================================================

print("=" * 70)
print("SHOPPER SPECTRUM - RECOMMENDATION SYSTEM TEST")
print("=" * 70)

print("\nLoading product similarity matrix...")

similarity_df = pd.read_csv(
    SIMILARITY_PATH,
    index_col=0
)

similarity_df.index = similarity_df.index.astype(str)
similarity_df.columns = similarity_df.columns.astype(str)

print(
    f"Products available for recommendation: "
    f"{len(similarity_df):,}"
)


print("\nLoading product information...")

df = pd.read_csv(
    CLEANED_DATA_PATH,
    usecols=["StockCode", "Description"]
)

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

product_info = (
    df
    .drop_duplicates("StockCode")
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

        print(
            f"\nProduct {stock_code} "
            f"is not available."
        )

        return

    recommendations = (
        similarity_df[stock_code]
        .drop(index=stock_code)
        .sort_values(ascending=False)
        .head(number_of_recommendations)
    )

    print("\n" + "-" * 70)

    if stock_code in product_info.index:

        print(
            f"Input Product: {stock_code}"
        )

        print(
            f"Description: "
            f"{product_info.loc[stock_code, 'Description']}"
        )

    print("-" * 70)

    print(
        f"{'StockCode':<15}"
        f"{'Similarity':<15}"
        f"Description"
    )

    print("-" * 70)

    for code, score in recommendations.items():

        description = (
            product_info.loc[code, "Description"]
            if code in product_info.index
            else "Unknown Product"
        )

        print(
            f"{code:<15}"
            f"{score:<15.4f}"
            f"{description}"
        )


# =========================================================
# SELECT TEST PRODUCTS
# =========================================================

test_products = list(
    similarity_df.index[:5]
)


# =========================================================
# TEST RECOMMENDATIONS
# =========================================================

print("\nTesting first five available products...")

for product in test_products:

    recommend_products(
        product,
        number_of_recommendations=5
    )


# =========================================================
# TEST INVALID PRODUCT
# =========================================================

print("\n" + "=" * 70)
print("INVALID PRODUCT TEST")
print("=" * 70)

recommend_products(
    "INVALID_PRODUCT",
    number_of_recommendations=5
)


# =========================================================
# COMPLETED
# =========================================================

print("\n" + "=" * 70)
print("RECOMMENDATION TESTING COMPLETED")
print("=" * 70)