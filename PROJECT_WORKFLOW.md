# Shopper Spectrum – Project Workflow

## 1. Introduction

Shopper Spectrum is an intelligent retail analytics and recommendation platform that analyzes customer purchasing behavior, segments customers using RFM analysis and K-Means clustering, and generates product recommendations using collaborative filtering and a hybrid recommendation approach.

The project follows a structured workflow, starting with retail transaction data inspection and ending with an interactive Streamlit dashboard.

## 2. Overall Project Workflow

The project consists of the following major stages:

1. Dataset Inspection
2. Data Quality Assessment
3. Data Preprocessing
4. RFM Analysis
5. RFM Visualization
6. Customer Segmentation
7. Product Recommendation
8. Hybrid Recommendation
9. Interactive Dashboard

## 3. Detailed Workflow

### Step 1: Dataset Inspection

**Script:** `Source_Code/01_Data_Inspection/inspect_dataset.py`

The original retail transaction dataset is inspected to understand its structure and contents.

This stage examines:

- Dataset dimensions
- Available columns
- Data types
- Sample transaction records

**Input:** `Dataset/raw/online_retail.csv`

### Step 2: Data Quality Assessment

**Script:** `Source_Code/02_Data_Quality/data_quality_check.py`

The dataset is examined to identify potential data quality issues before further processing.

This stage supports the assessment of:

- Missing values
- Duplicate records
- Data consistency
- General dataset quality

### Step 3: Data Preprocessing

**Script:** `Source_Code/03_Data_Preprocessing/preprocess_data.py`

The original transaction data is processed to prepare it for customer analytics and recommendation tasks.

The processed transaction dataset is stored as:

`Dataset/processed/cleaned_online_retail.csv`

The cleaned dataset contains 392,692 records and 9 columns, including the calculated `TotalAmount` field.

### Step 4: RFM Analysis

**Script:** `Source_Code/04_RFM_Analysis/rfm_analysis.py`

RFM analysis evaluates customers using three important dimensions:

- **Recency:** How recently a customer made a purchase.
- **Frequency:** How frequently a customer made purchases.
- **Monetary:** How much a customer spent.

The customer-level RFM information is stored in:

`Dataset/processed/customer_rfm.csv`

### Step 5: RFM Visualization

**Script:** `Source_Code/05_RFM_Visualization/rfm_visualization.py`

This stage provides visual representations of the customer RFM analysis to help understand purchasing behavior and customer characteristics.

### Step 6: Customer Segmentation

**Scripts:**

- `Source_Code/06_Customer_Segmentation/cluster_analysis.py`
- `Source_Code/06_Customer_Segmentation/cluster_profile.py`

K-Means clustering is used to group customers based on their RFM characteristics.

The clustering process evaluates different cluster counts using the Silhouette Score.

The resulting datasets include:

- `Dataset/processed/customer_segments.csv`
- `Dataset/processed/cluster_summary.csv`

The generated customer segmentation dataset contains 4,338 customer records.

### Step 7: Product Recommendation

**Script:** `Source_Code/07_Product_Recommendation/product_recommendation.py`

The product recommendation module uses customer purchasing patterns to identify products that are similar to one another.

The process includes:

1. Creating a customer-product purchase matrix.
2. Converting purchase information into binary purchase indicators.
3. Calculating product-to-product cosine similarity.
4. Generating product recommendations.

The resulting similarity matrix is stored as:

`Dataset/processed/product_similarity.csv`

This matrix is approximately 178.52 MB and is excluded from the GitHub repository because of its file size. It can be regenerated locally using the recommendation script.

### Step 8: Hybrid Recommendation

**Script:** `Source_Code/08_Hybrid_Recommendation/hybrid_recommendation.py`

The hybrid recommendation module combines product similarity and popularity information to calculate a final recommendation score.

The scoring formula is:

**Hybrid Score = (0.70 × Similarity Score) + (0.30 × Popularity Score)**

This approach combines collaborative similarity information with product popularity.

The generated sample recommendations are stored in:

`Dataset/processed/hybrid_product_recommendations.csv`

### Step 9: Interactive Dashboard

**Script:** `Source_Code/dashboard/app.py`

The Streamlit dashboard provides an interactive interface for exploring the project's analytical results and recommendation functionality.

To launch the dashboard, run:

```powershell
streamlit run Source_Code\dashboard\app.py
```

The dashboard brings the project's customer analytics, segmentation, and recommendation capabilities together in one interface.

## 4. Important Project Outputs

| Output File                          | Purpose                              |
| ------------------------------------ | ------------------------------------ |
| `cleaned_online_retail.csv`          | Processed retail transaction data    |
| `customer_rfm.csv`                   | Customer RFM metrics                 |
| `customer_segments.csv`              | Customer clustering results          |
| `cluster_summary.csv`                | Summary of customer clusters         |
| `product_similarity.csv`             | Product-to-product similarity matrix |
| `hybrid_product_recommendations.csv` | Sample hybrid recommendations        |

## 5. Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Plotly
- Streamlit

## 6. Conclusion

The Shopper Spectrum workflow transforms raw retail transaction data into meaningful customer insights and product recommendations.

By combining RFM analysis, K-Means clustering, cosine similarity, product popularity, and an interactive Streamlit dashboard, the project provides an integrated approach to customer segmentation and retail recommendation analytics.
