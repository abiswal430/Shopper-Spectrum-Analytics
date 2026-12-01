# Project Results and Analysis

## 1. Introduction

Shopper Spectrum is an intelligent retail analytics and product recommendation project developed using Python, machine learning, and Streamlit.

This document summarises the datasets processed, analytical outputs generated, customer segmentation results, and product recommendation results obtained during project implementation.

## 2. Dataset Overview

The project uses an Online Retail transaction dataset.

### 2.1 Raw Dataset

**File:** `Dataset/raw/online_retail.csv`

| Attribute                 |                 Result |
| ------------------------- | ---------------------: |
| Total transaction records |                541,909 |
| Total columns             |                      8 |
| File size                 | Approximately 46.33 MB |

The raw dataset includes invoice information, product details, purchase quantities, invoice dates, unit prices, customer identifiers, and country information.

### 2.2 Cleaned Dataset

**File:** `Dataset/processed/cleaned_online_retail.csv`

| Attribute                     |                 Result |
| ----------------------------- | ---------------------: |
| Processed transaction records |                392,692 |
| Total columns                 |                      9 |
| File size                     | Approximately 36.29 MB |

The processed dataset includes the original transaction attributes and an additional `TotalAmount` column.

## 3. Customer RFM Analysis Results

RFM analysis was performed to understand customer purchasing behaviour through Recency, Frequency, and Monetary metrics.

**Output file:** `Dataset/processed/customer_rfm.csv`

| Attribute         |                       Result |
| ----------------- | ---------------------------: |
| Customer records  |                        4,338 |
| Total RFM metrics |                            3 |
| Metrics           | Recency, Frequency, Monetary |

The generated dataset contains customer-level purchasing information that is subsequently used for customer segmentation.

## 4. Customer Segmentation Results

K-Means clustering was applied to customer RFM characteristics.

The implementation uses silhouette score to help select a suitable number of clusters.

**Generated output files:**

- `Dataset/processed/customer_segments.csv`
- `Dataset/processed/cluster_summary.csv`

### 4.1 Segmentation Output

| Attribute                 |           Result |
| ------------------------- | ---------------: |
| Customer records          |            4,338 |
| Generated clusters        |                2 |
| Clustering algorithm      |          K-Means |
| Cluster evaluation method | Silhouette Score |

The generated segmentation dataset contains customer identifiers, RFM metrics, cluster assignments, and segment information.

### 4.2 Cluster Summary

The cluster summary provides aggregate RFM information for the resulting customer groups.

**Output file:** `Dataset/processed/cluster_summary.csv`

The summary contains two cluster records and four columns:

- Cluster
- Recency
- Frequency
- Monetary

## 5. Product Recommendation Results

The product recommendation module uses customer-product purchase information and cosine similarity to calculate product-to-product relationships.

### 5.1 Customer-Product Matrix

The processed transaction data contains:

| Attribute        | Result |
| ---------------- | -----: |
| Customer records |  4,338 |
| Product records  |  3,665 |

### 5.2 Product Similarity Matrix

**Generated file:** `Dataset/processed/product_similarity.csv`

| Attribute                  |    Result |
| -------------------------- | --------: |
| Matrix rows                |     3,665 |
| Matrix columns             |     3,665 |
| Total products represented |     3,665 |
| Approximate file size      | 178.52 MB |

The similarity matrix is generated using cosine similarity.

The file is excluded from GitHub because it exceeds GitHub's individual file-size limit. It remains a locally generated project output and can be recreated using the product recommendation script.

## 6. Hybrid Recommendation Results

The hybrid recommendation module combines product similarity and product popularity information.

### 6.1 Hybrid Scoring Formula

The project implements the following weighted formula:

**Hybrid Score = (0.70 × Similarity Score) + (0.30 × Popularity Score)**

The formula assigns:

- 70% weight to similarity.
- 30% weight to popularity.

### 6.2 Generated Recommendation Output

**Output file:** `Dataset/processed/hybrid_product_recommendations.csv`

| Attribute                        | Result |
| -------------------------------- | -----: |
| Generated recommendation records |      5 |
| Total columns                    |      5 |
| Output format                    |    CSV |

The output includes:

- StockCode
- Description
- SimilarityScore
- PopularityScore
- HybridScore

The recommendation results are ranked using the calculated hybrid score.

## 7. Summary of Major Project Outputs

| Project Output                | Records / Dimensions |
| ----------------------------- | -------------------: |
| Raw retail dataset            |         541,909 rows |
| Cleaned retail dataset        |         392,692 rows |
| Customer RFM dataset          |      4,338 customers |
| Customer segmentation dataset |      4,338 customers |
| Cluster summary               |           2 clusters |
| Product similarity matrix     |        3,665 × 3,665 |
| Hybrid recommendation output  |            5 records |

## 8. Project Execution Scripts

The following scripts are responsible for generating the major project outputs.

| Project Stage           | Python Script                                                     |
| ----------------------- | ----------------------------------------------------------------- |
| Dataset inspection      | `Source_Code/01_Data_Inspection/inspect_dataset.py`               |
| Data quality assessment | `Source_Code/02_Data_Quality/data_quality_check.py`               |
| Data preprocessing      | `Source_Code/03_Data_Preprocessing/preprocess_data.py`            |
| RFM analysis            | `Source_Code/04_RFM_Analysis/rfm_analysis.py`                     |
| Customer segmentation   | `Source_Code/06_Customer_Segmentation/cluster_analysis.py`        |
| Product recommendation  | `Source_Code/07_Product_Recommendation/product_recommendation.py` |
| Hybrid recommendation   | `Source_Code/08_Hybrid_Recommendation/hybrid_recommendation.py`   |
| Streamlit dashboard     | `Source_Code/dashboard/app.py`                                    |

## 9. Project Limitations

The project has the following implementation considerations:

1. The analysis is based on the available historical online retail transaction dataset.
2. Customer segmentation depends on the RFM characteristics derived from the available transactions.
3. Product similarity depends on historical customer-product purchasing patterns.
4. The product similarity matrix is relatively large and must be generated locally.
5. The hybrid recommendation output contains five sample recommendation records generated by the current implementation.

These considerations should be taken into account when interpreting the analytical results.

## 10. Conclusion

Shopper Spectrum successfully processes online retail transaction data and generates customer-level analytical outputs, customer segments, product similarity information, and hybrid product recommendations.

The project integrates data preprocessing, RFM analysis, K-Means clustering, cosine similarity, popularity scoring, and a Streamlit-based presentation layer.

The generated outputs demonstrate the implementation of an integrated retail customer analytics and recommendation workflow.
