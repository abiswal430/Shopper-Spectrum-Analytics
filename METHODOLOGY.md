# Shopper Spectrum – Project Methodology

## 1. Introduction

Shopper Spectrum uses data analytics and machine learning techniques to understand customer purchasing behavior, identify customer segments, and generate relevant product recommendations.

The project combines the following methodologies:

1. Recency, Frequency, and Monetary (RFM) Analysis
2. K-Means Clustering
3. Silhouette Score-Based Cluster Selection
4. Collaborative Product Recommendation Using Cosine Similarity
5. Product Popularity-Based Recommendation
6. Hybrid Recommendation System

## 2. RFM Analysis

RFM analysis is a customer segmentation technique that evaluates purchasing behavior using three dimensions.

### 2.1 Recency

Recency measures how recently a customer made a purchase.

- A lower recency value indicates a more recent purchase.
- A higher recency value indicates that more time has passed since the customer's last purchase.

### 2.2 Frequency

Frequency measures how frequently a customer makes purchases.

- Higher frequency indicates more purchasing activity.
- Lower frequency indicates fewer purchases.

### 2.3 Monetary

Monetary measures the amount of money spent by a customer.

- Higher monetary values indicate greater customer spending.
- Lower monetary values indicate comparatively lower spending.

### 2.4 RFM Output

The project generates customer-level RFM information and stores it in:

`Dataset/processed/customer_rfm.csv`

The resulting dataset contains 4,338 customer records and four columns:

- CustomerID
- Recency
- Frequency
- Monetary

## 3. Customer Segmentation Using K-Means

### 3.1 Introduction

K-Means is an unsupervised machine learning algorithm that groups similar data points into clusters.

In Shopper Spectrum, K-Means is applied to customer RFM characteristics to identify groups of customers with similar purchasing behavior.

### 3.2 Working Principle

The K-Means algorithm works through the following steps:

1. Select the number of clusters (K).
2. Initialize cluster centroids.
3. Assign each customer to the nearest centroid.
4. Calculate updated centroids based on assigned customers.
5. Repeat the assignment and centroid update process until the clusters stabilize.

### 3.3 Cluster Selection

The project evaluates different cluster counts using the Silhouette Score.

The Silhouette Score helps assess how well-separated the generated clusters are.

A higher Silhouette Score generally indicates better-defined clusters.

The clustering implementation uses:

- Algorithm: K-Means
- Random state: 42
- Number of initializations: 10
- Generated clusters: 2

### 3.4 Segmentation Output

The customer segmentation results are saved in:

`Dataset/processed/customer_segments.csv`

The cluster-level summary is saved in:

`Dataset/processed/cluster_summary.csv`

These outputs support the analysis and interpretation of customer groups.

## 4. Product Recommendation Using Cosine Similarity

### 4.1 Introduction

The product recommendation module uses customer purchasing patterns to identify products that are similar to one another.

It uses a customer-product purchase matrix and cosine similarity.

### 4.2 Customer-Product Purchase Matrix

A customer-product purchase matrix is created using:

- CustomerID as rows
- StockCode as columns
- Purchase information as matrix values

The purchase values are converted into binary indicators:

- 1: The customer purchased the product.
- 0: The customer did not purchase the product.

### 4.3 Cosine Similarity

Cosine similarity measures the similarity between two vectors by comparing their direction.

The mathematical formula is:

Cosine Similarity(A, B) = (A · B) / (||A|| × ||B||)

Where:

- A and B represent product vectors.
- A · B represents their dot product.
- ||A|| and ||B|| represent their vector magnitudes.

The resulting similarity values help identify products with similar customer purchasing patterns.

### 4.4 Similarity Matrix

The project calculates product-to-product cosine similarity using Scikit-learn.

The generated matrix contains:

- 3,665 products
- 3,665 product similarity columns
- Approximately 178.52 MB of data

The matrix is saved locally as:

`Dataset/processed/product_similarity.csv`

Because of its large size, this generated file is excluded from the GitHub repository. It can be regenerated using the product recommendation script.

## 5. Product Popularity-Based Recommendation

Product popularity provides another way to identify relevant products.

The hybrid recommendation implementation calculates product popularity using transaction information.

The popularity calculation uses purchase counts and applies Min-Max normalization to produce a normalized popularity score.

Min-Max normalization scales values into a common range, making them suitable for combination with similarity scores.

## 6. Hybrid Recommendation System

### 6.1 Introduction

The hybrid recommendation system combines two recommendation signals:

1. Product similarity score
2. Product popularity score

Combining these signals helps balance purchasing-pattern similarity with overall product popularity.

### 6.2 Hybrid Scoring Formula

The project uses the following weighted formula:

**Hybrid Score = (0.70 × Similarity Score) + (0.30 × Popularity Score)**

Where:

- Similarity Score has a weight of 70%.
- Popularity Score has a weight of 30%.
- Hybrid Score represents the final combined recommendation score.

### 6.3 Recommendation Generation

The hybrid recommendation module:

1. Retrieves product similarity information.
2. Calculates product popularity.
3. Normalizes popularity scores.
4. Combines similarity and popularity using the weighted formula.
5. Sorts products according to their hybrid scores.
6. Generates the recommended products.

The sample recommendations are stored in:

`Dataset/processed/hybrid_product_recommendations.csv`

## 7. Technology and Libraries

| Technology   | Purpose                                  |
| ------------ | ---------------------------------------- |
| Python       | Main programming language                |
| Pandas       | Data manipulation and analysis           |
| NumPy        | Numerical operations                     |
| Scikit-learn | K-Means clustering and cosine similarity |
| Matplotlib   | Data visualization                       |
| Seaborn      | Statistical visualization                |
| Plotly       | Interactive visualizations               |
| Streamlit    | Interactive dashboard                    |

## 8. Methodology Workflow Summary

The complete methodology follows this sequence:

1. Load and inspect retail transaction data.
2. Assess dataset quality.
3. Prepare the cleaned transaction dataset.
4. Calculate customer RFM metrics.
5. Visualize customer purchasing characteristics.
6. Apply K-Means clustering to segment customers.
7. Evaluate cluster counts using the Silhouette Score.
8. Create a customer-product purchase matrix.
9. Calculate product similarity using cosine similarity.
10. Calculate and normalize product popularity.
11. Combine recommendation scores using the hybrid formula.
12. Present project functionality through the Streamlit dashboard.

## 9. Conclusion

Shopper Spectrum combines customer analytics and recommendation techniques to transform retail transaction data into meaningful insights.

RFM analysis helps understand customer purchasing behavior, K-Means clustering identifies customer groups, and cosine similarity identifies products with similar purchasing patterns.

Finally, the hybrid recommendation system combines product similarity and popularity to generate product recommendations.

Together, these methodologies provide an integrated approach to customer segmentation and intelligent retail product recommendations.
