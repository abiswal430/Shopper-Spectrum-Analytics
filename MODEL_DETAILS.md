# Machine Learning and Recommendation Model Details

## 1. Introduction

Shopper Spectrum uses customer analytics, machine learning, and recommendation techniques to understand purchasing behaviour and identify relevant products.

The project combines the following methods:

1. RFM (Recency, Frequency, Monetary) analysis
2. K-Means clustering
3. Silhouette score
4. Customer-product purchase matrix
5. Cosine similarity
6. Product popularity scoring
7. Hybrid recommendation

Each method has a specific role in the overall analytical workflow.

## 2. RFM Analysis

RFM analysis is a customer analytics technique used to understand customer purchasing behaviour through three dimensions.

### 2.1 Recency

Recency measures how recently a customer made a purchase.

A customer who purchased more recently has a lower recency value when recency is measured as the number of days since the last purchase.

### 2.2 Frequency

Frequency measures how often a customer has made purchases during the available transaction period.

It helps identify differences between customers who purchase frequently and those who purchase occasionally.

### 2.3 Monetary

Monetary represents the monetary value associated with a customer's purchases.

It helps understand the purchasing value contributed by different customers.

### 2.4 RFM Output

The project generates a customer-level RFM dataset containing:

- CustomerID
- Recency
- Frequency
- Monetary

**Output file:**

`Dataset/processed/customer_rfm.csv`

## 3. K-Means Customer Segmentation

K-Means is an unsupervised machine learning algorithm used to divide data points into groups called clusters.

In Shopper Spectrum, K-Means is applied to customer RFM characteristics to identify groups of customers with similar purchasing behaviour.

### 3.1 How K-Means Works

The general process is:

1. Select the number of clusters, represented by K.
2. Initialise cluster centroids.
3. Assign each data point to its nearest centroid.
4. Recalculate the centroid of each cluster.
5. Repeat the assignment and centroid-update steps until the clustering process converges.

### 3.2 Cluster Selection

The project uses silhouette score to help select the number of clusters.

The implementation also uses:

- `random_state=42`
- `n_init=10`

These settings support reproducibility and multiple centroid initialisations.

### 3.3 Segmentation Output

The project generates customer segmentation results and a cluster summary.

Output files:

- `Dataset/processed/customer_segments.csv`
- `Dataset/processed/cluster_summary.csv`

The generated customer segmentation dataset contains 4,338 customer records and two resulting clusters.

## 4. Silhouette Score

Silhouette score is a clustering evaluation metric used to assess how well data points fit within their assigned clusters compared with other clusters.

It considers:

- Cohesion: How close a data point is to other points in its own cluster.
- Separation: How far a data point is from points in neighbouring clusters.

The silhouette score ranges from -1 to +1.

| Score       | General Interpretation                                     |
| ----------- | ---------------------------------------------------------- |
| Close to +1 | The point is well matched to its own cluster.              |
| Around 0    | The point may lie near a cluster boundary.                 |
| Close to -1 | The point may have been assigned to an unsuitable cluster. |

In this project, silhouette score is used to help determine a suitable cluster count.

## 5. Product Recommendation Using Cosine Similarity

The product recommendation module uses customer purchasing information to calculate similarities between products.

### 5.1 Customer-Product Purchase Matrix

The transaction dataset is transformed into a customer-product matrix.

- Rows represent customers.
- Columns represent products.
- Matrix values indicate whether a customer purchased a product.

The implementation converts positive purchase values into binary purchase indicators.

### 5.2 Cosine Similarity

Cosine similarity measures the similarity between two vectors based on the cosine of the angle between them.

Its mathematical expression is:

\[
\text{Cosine Similarity}(A,B) =
\frac{A \cdot B}{\|A\| \times \|B\|}
\]

Where:

- A and B represent two product vectors.
- \(A \cdot B\) represents their dot product.
- \(\|A\|\) and \(\|B\|\) represent their vector magnitudes.

A higher cosine similarity indicates a stronger similarity between the purchase patterns of two products.

### 5.3 Product Similarity Matrix

The project calculates product-to-product similarity using the customer-product purchase matrix.

The generated matrix has:

- 3,665 product rows.
- 3,665 product columns.

**Output file:**

`Dataset/processed/product_similarity.csv`

This matrix is approximately 178.52 MB and is excluded from the GitHub repository because of its size. It can be regenerated using the product recommendation script.

## 6. Product Popularity Scoring

Product popularity provides an additional signal for the recommendation system.

The hybrid recommendation implementation calculates product-level purchase information, including:

- Purchase count
- Number of unique customers
- Quantity sold
- Sales value

The popularity score used in the hybrid calculation is based on purchase count and is normalised using min-max scaling.

Min-max normalisation transforms values into a common scale, making them suitable for combination with the similarity score.

## 7. Hybrid Recommendation Model

Shopper Spectrum combines product similarity and product popularity to produce a hybrid recommendation score.

### 7.1 Hybrid Scoring Formula

The implemented formula is:

\[
\text{Hybrid Score} =
(0.70 \times \text{Similarity Score}) +
(0.30 \times \text{Popularity Score})
\]

### 7.2 Components of the Formula

**Similarity Score — 70%**

This component gives greater importance to how closely products are related based on customer purchasing patterns.

**Popularity Score — 30%**

This component incorporates product popularity based on purchase count.

### 7.3 Why Use a Hybrid Approach?

Using both components allows the recommendation process to consider two different types of information:

- Product relationships based on purchasing patterns.
- Overall product popularity.

The combined score provides a single ranking value for the hybrid recommendation output.

### 7.4 Recommendation Output

The hybrid recommendation script generates:

`Dataset/processed/hybrid_product_recommendations.csv`

The output contains:

- StockCode
- Description
- SimilarityScore
- PopularityScore
- HybridScore

The implementation generates five sample recommendations in this output.

## 8. Model Implementation Files

The following scripts implement the project's analytics and recommendation methods.

| Method                 | Implementation File                                               |
| ---------------------- | ----------------------------------------------------------------- |
| RFM Analysis           | `Source_Code/04_RFM_Analysis/rfm_analysis.py`                     |
| RFM Visualization      | `Source_Code/05_RFM_Visualization/rfm_visualization.py`           |
| K-Means Segmentation   | `Source_Code/06_Customer_Segmentation/cluster_analysis.py`        |
| Cluster Profiling      | `Source_Code/06_Customer_Segmentation/cluster_profile.py`         |
| Product Similarity     | `Source_Code/07_Product_Recommendation/product_recommendation.py` |
| Recommendation Testing | `Source_Code/07_Product_Recommendation/test_recommendations.py`   |
| Hybrid Recommendation  | `Source_Code/08_Hybrid_Recommendation/hybrid_recommendation.py`   |

## 9. Model Execution Sequence

The main analytical and recommendation sequence is:

1. Prepare the cleaned transaction dataset.
2. Generate customer-level RFM metrics.
3. Apply K-Means clustering to customer RFM characteristics.
4. Evaluate candidate cluster counts using silhouette score.
5. Construct the customer-product purchase matrix.
6. Calculate product-to-product cosine similarity.
7. Calculate product popularity information.
8. Normalise the popularity score.
9. Combine similarity and popularity using the hybrid scoring formula.
10. Generate the ranked hybrid recommendation output.

## 10. Conclusion

Shopper Spectrum combines customer analytics and machine learning techniques to analyse retail purchasing behaviour.

RFM analysis provides customer-level purchasing metrics, K-Means identifies customer groups, cosine similarity measures relationships between products, and popularity scoring adds another recommendation signal.

The hybrid recommendation approach combines these signals using a weighted formula to produce product recommendations based on the available transaction data.
