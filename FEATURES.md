# Shopper Spectrum – Project Features

## 1. Introduction

Shopper Spectrum is an intelligent retail analytics and product recommendation platform designed to analyze customer purchasing behavior, identify customer segments, and generate relevant product recommendations.

The project combines data analysis, machine learning, recommendation techniques, and interactive visualization through a Streamlit dashboard.

## 2. Retail Dataset Analysis

The project uses the Online Retail transaction dataset to understand purchasing patterns and customer behavior.

Key capabilities include:

- Inspecting retail transaction records.
- Examining dataset dimensions and column information.
- Assessing missing values and duplicate records.
- Preparing transaction data for further analysis.
- Generating processed datasets for analytical tasks.

## 3. Data Preprocessing

The data preprocessing module prepares the original retail dataset for customer analysis and recommendation tasks.

Key capabilities include:

- Processing the original transaction data.
- Preparing cleaned transaction records.
- Calculating the `TotalAmount` field.
- Saving the processed dataset for subsequent project modules.

**Output:** `Dataset/processed/cleaned_online_retail.csv`

## 4. RFM Customer Analysis

Shopper Spectrum uses Recency, Frequency, and Monetary (RFM) analysis to understand customer purchasing behavior.

The three RFM dimensions are:

- **Recency:** Measures how recently a customer purchased a product.
- **Frequency:** Measures how frequently a customer makes purchases.
- **Monetary:** Measures how much a customer spends.

The customer-level RFM information is saved in:

`Dataset/processed/customer_rfm.csv`

## 5. Customer Segmentation Using K-Means

The project uses the K-Means clustering algorithm to group customers according to their RFM characteristics.

Key capabilities include:

- Grouping customers with similar purchasing behavior.
- Evaluating different cluster counts using the Silhouette Score.
- Generating customer cluster assignments.
- Creating cluster-level summaries.

Generated outputs:

- `Dataset/processed/customer_segments.csv`
- `Dataset/processed/cluster_summary.csv`

The generated segmentation dataset contains 4,338 customer records and two customer clusters.

## 6. Customer Cluster Analysis and Visualization

The project includes visualization functionality to help understand customer purchasing characteristics and segmentation results.

These visualizations support the interpretation and comparison of customer groups.

The project uses Matplotlib, Seaborn, and Plotly for data visualization.

## 7. Product Recommendation System

Shopper Spectrum includes a product recommendation module based on customer purchasing patterns.

Key capabilities include:

- Creating a customer-product purchase matrix.
- Converting purchase information into binary indicators.
- Calculating product-to-product similarity.
- Using cosine similarity to identify related products.
- Generating product recommendations.

The similarity matrix is saved locally as:

`Dataset/processed/product_similarity.csv`

This generated file is approximately 178.52 MB and is excluded from GitHub because of its large size.

## 8. Product Popularity Analysis

The hybrid recommendation module also considers product popularity.

Key capabilities include:

- Calculating product purchase counts.
- Measuring product popularity using transaction information.
- Applying Min-Max normalization to popularity scores.

The normalized popularity score is used as one of the inputs to the hybrid recommendation model.

## 9. Hybrid Product Recommendation

The hybrid recommendation system combines product similarity and product popularity to calculate a final recommendation score.

The project uses the following weighted formula:

**Hybrid Score = (0.70 × Similarity Score) + (0.30 × Popularity Score)**

Key capabilities include:

- Combining similarity and popularity scores.
- Calculating weighted recommendation scores.
- Ranking products using the final hybrid score.
- Generating sample product recommendations.

Generated output:

`Dataset/processed/hybrid_product_recommendations.csv`

## 10. Interactive Streamlit Dashboard

The project provides an interactive dashboard developed using Streamlit.

The dashboard brings together the project's analytical and recommendation functionality in a single interface.

It provides access to the customer analytics, segmentation, and recommendation capabilities implemented in the project.

To launch the dashboard:

```powershell
streamlit run Source_Code\dashboard\app.py
```

## 11. Technologies and Libraries

| Technology   | Application                                  |
| ------------ | -------------------------------------------- |
| Python       | Main programming language                    |
| Pandas       | Data manipulation                            |
| NumPy        | Numerical operations                         |
| Scikit-learn | Machine learning and similarity calculations |
| Matplotlib   | Data visualization                           |
| Seaborn      | Statistical visualization                    |
| Plotly       | Interactive charts                           |
| Streamlit    | Dashboard development                        |

## 12. Key Project Outputs

| Output File                          | Description                       |
| ------------------------------------ | --------------------------------- |
| `cleaned_online_retail.csv`          | Processed retail transaction data |
| `customer_rfm.csv`                   | Customer RFM metrics              |
| `customer_segments.csv`              | Customer segmentation results     |
| `cluster_summary.csv`                | Customer cluster summary          |
| `product_similarity.csv`             | Product similarity matrix         |
| `hybrid_product_recommendations.csv` | Sample hybrid recommendations     |

## 13. Conclusion

Shopper Spectrum integrates retail data analysis, RFM-based customer analytics, K-Means clustering, cosine similarity, product popularity, and hybrid recommendation techniques.

These features transform retail transaction data into meaningful customer insights and product recommendations through an interactive Streamlit application.
