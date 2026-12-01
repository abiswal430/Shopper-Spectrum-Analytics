# Project Architecture

## 1. Introduction

Shopper Spectrum is a data analytics and recommendation platform built using Python and Streamlit. It processes online retail transaction data to analyse customer purchasing behaviour, segment customers using RFM metrics and K-Means clustering, and generate product recommendations using similarity and popularity information.

The project is organised into separate modules so that each stage of the data processing and analysis workflow can be executed and maintained independently.

## 2. High-Level Architecture

The application follows a modular data-processing architecture. Raw transaction data is processed into structured datasets, which are then used by customer analytics, segmentation, and product recommendation modules.

The Streamlit dashboard provides the user-facing interface for exploring the available project outputs.

### Architecture Diagram

```mermaid
flowchart TD
    A["Online Retail Dataset"] --> B["Data Inspection"]
    B --> C["Data Quality Assessment"]
    C --> D["Data Preprocessing"]
    D --> E["Cleaned Transaction Dataset"]

    E --> F["RFM Analysis"]
    F --> G["Customer RFM Dataset"]
    G --> H["K-Means Customer Segmentation"]
    H --> I["Customer Segments"]
    H --> J["Cluster Summary"]

    E --> K["Customer-Product Purchase Matrix"]
    K --> L["Cosine Similarity"]
    L --> M["Product Similarity Matrix"]

    E --> N["Product Popularity Calculation"]
    M --> O["Hybrid Recommendation"]
    N --> O
    O --> P["Hybrid Product Recommendations"]

    I --> Q["Streamlit Dashboard"]
    J --> Q
    P --> Q
```

## 3. Dataset Input and Storage Layer

The project uses an online retail transaction dataset as its primary input.

The dataset contains transaction-level information, including:

- Invoice number
- Product stock code
- Product description
- Quantity purchased
- Invoice date
- Unit price
- Customer ID
- Country

The project maintains separate directories for raw and processed datasets.

**Raw dataset:**

- `Dataset/raw/online_retail.csv`

**Processed datasets:**

- `Dataset/processed/cleaned_online_retail.csv`
- `Dataset/processed/customer_rfm.csv`
- `Dataset/processed/customer_segments.csv`
- `Dataset/processed/cluster_summary.csv`
- `Dataset/processed/hybrid_product_recommendations.csv`

The generated product similarity matrix is also stored locally as `Dataset/processed/product_similarity.csv`. It is excluded from GitHub because of its large file size and can be regenerated using the recommendation script.

## 4. Data Inspection and Quality Assessment Layer

The first stage examines the input dataset and checks its structure and data quality.

The following scripts are used:

- `Source_Code/01_Data_Inspection/inspect_dataset.py`
- `Source_Code/02_Data_Quality/data_quality_check.py`

This stage helps understand the dataset before further processing and analysis.

## 5. Data Preprocessing Layer

The preprocessing module prepares the transaction data for subsequent analytical operations.

**Main script:**

`Source_Code/03_Data_Preprocessing/preprocess_data.py`

The cleaned transaction dataset is saved as:

`Dataset/processed/cleaned_online_retail.csv`

This processed dataset is used by the downstream RFM and recommendation workflows.

## 6. Customer Analytics and RFM Layer

The RFM analysis module evaluates customer purchasing behaviour using three metrics:

- **Recency:** How recently a customer made a purchase.
- **Frequency:** How frequently a customer made purchases.
- **Monetary:** The monetary value associated with customer purchases.

**Main script:**

`Source_Code/04_RFM_Analysis/rfm_analysis.py`

The customer-level RFM results are saved as:

`Dataset/processed/customer_rfm.csv`

The project also contains a separate visualization module:

`Source_Code/05_RFM_Visualization/rfm_visualization.py`

## 7. Customer Segmentation Layer

The customer segmentation module applies the K-Means clustering algorithm to group customers according to their RFM characteristics.

The implementation uses silhouette score to help select the number of clusters.

**Main scripts:**

- `Source_Code/06_Customer_Segmentation/cluster_analysis.py`
- `Source_Code/06_Customer_Segmentation/cluster_profile.py`

The generated outputs include:

- `Dataset/processed/customer_segments.csv`
- `Dataset/processed/cluster_summary.csv`

These files contain customer cluster assignments and summary information about the resulting groups.

## 8. Product Recommendation Layer

The product recommendation module analyses relationships between customers and products.

It creates a customer-product purchase matrix and applies cosine similarity to calculate product-to-product similarity.

**Main script:**

`Source_Code/07_Product_Recommendation/product_recommendation.py`

The generated similarity matrix is stored locally as:

`Dataset/processed/product_similarity.csv`

The project also contains a recommendation testing script:

`Source_Code/07_Product_Recommendation/test_recommendations.py`

## 9. Hybrid Recommendation Layer

The hybrid recommendation module combines product similarity and product popularity information to calculate a final recommendation score.

The implemented scoring formula is:

**Hybrid Score = (0.70 × Similarity Score) + (0.30 × Popularity Score)**

The two components contribute different information:

- Similarity Score represents the relationship between products.
- Popularity Score represents product popularity based on purchase information.

**Main script:**

`Source_Code/08_Hybrid_Recommendation/hybrid_recommendation.py`

The generated recommendation output is saved as:

`Dataset/processed/hybrid_product_recommendations.csv`

## 10. Streamlit Presentation Layer

The Streamlit dashboard acts as the user-facing interface of Shopper Spectrum.

**Main application file:**

`Source_Code/dashboard/app.py`

It provides an interactive way to access the project's analytics and recommendation functionality.

The dashboard is launched using:

```bash
streamlit run Source_Code/dashboard/app.py
```

## 11. Data Flow Between Modules

The main processing sequence is:

1. The online retail dataset is provided as the input.
2. Data inspection and quality assessment are performed.
3. Transaction data is processed into a cleaned dataset.
4. RFM analysis generates customer-level metrics.
5. K-Means clustering groups customers using their RFM characteristics.
6. Product recommendation processing calculates product similarity.
7. Product popularity information is calculated from transaction data.
8. The hybrid recommendation module combines similarity and popularity scores.
9. The Streamlit dashboard provides the user-facing interface for project outputs.

## 12. Technology Stack

| Component              | Technology                  |
| ---------------------- | --------------------------- |
| Programming Language   | Python                      |
| Data Processing        | Pandas, NumPy               |
| Machine Learning       | Scikit-learn                |
| Clustering             | K-Means                     |
| Similarity Calculation | Cosine Similarity           |
| Data Visualization     | Matplotlib, Seaborn, Plotly |
| Dashboard              | Streamlit                   |
| Version Control        | Git and GitHub              |

## 13. Conclusion

Shopper Spectrum uses a modular architecture to organise data preparation, customer analytics, customer segmentation, and product recommendation.

By combining RFM-based customer analysis, K-Means clustering, cosine similarity, and popularity-based scoring, the project provides an integrated approach to understanding customer behaviour and generating product recommendations.

The separation of processing modules makes the project easier to understand, maintain, and extend in the future.
