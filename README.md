# Shopper Spectrum

### Intelligent Customer Segmentation, Hybrid Recommendation, and Customer Behavior Analytics Platform

Shopper Spectrum is a Python-based retail analytics application developed to analyze historical retail transaction data, understand customer purchasing behavior, identify customer segments, and generate product recommendations.

The application combines Exploratory Data Analysis (EDA), Recency-Frequency-Monetary (RFM) analysis, K-Means clustering, product similarity calculations, and a hybrid recommendation approach.

An interactive Streamlit dashboard presents the analytical results through visualizations and customer and product insights.

---

## 1. Project Objectives

The primary objectives of Shopper Spectrum are:

- Analyze historical retail transaction data.
- Understand customer purchasing patterns and behavior.
- Perform Exploratory Data Analysis (EDA).
- Calculate Recency, Frequency, and Monetary (RFM) metrics.
- Segment customers using the K-Means clustering algorithm.
- Calculate product similarity using purchasing patterns.
- Generate product recommendations using a hybrid scoring approach.
- Present analytical results through an interactive Streamlit dashboard.

## 2. Technologies Used

| Category                | Technologies       |
| ----------------------- | ------------------ |
| Programming Language    | Python             |
| Dashboard Framework     | Streamlit          |
| Data Processing         | Pandas, NumPy      |
| Machine Learning        | Scikit-learn       |
| Similarity Calculation  | Cosine Similarity  |
| Data Visualization      | Plotly             |
| Development Environment | Visual Studio Code |
| Version Control         | Git and GitHub     |

## 3. Main Features

### 3.1 Interactive Dashboard

Provides an interactive interface for exploring retail transaction data, customer segments, recommendation results, and analytical insights.

### 3.2 Exploratory Data Analysis

Examines transaction records to understand:

- Sales distribution.
- Product demand.
- Customer purchasing activity.
- Monthly sales trends.
- Order value distribution.
- Country-wise sales performance.

### 3.3 RFM Analysis

Evaluates customers using three important metrics:

- **Recency:** Number of days since the customer's most recent purchase.
- **Frequency:** Number of unique invoices associated with the customer.
- **Monetary:** Total amount spent by the customer.

These metrics help understand customer purchasing behavior.

### 3.4 Customer Segmentation

Uses the K-Means clustering algorithm on standardized RFM features to group customers according to their purchasing behavior.

The current implementation uses two clusters.

### 3.5 Hybrid Product Recommendation

Combines purchasing-based product similarity and overall product popularity.

The hybrid recommendation score is calculated as:

**Hybrid Score = (0.70 × Similarity Score) + (0.30 × Popularity Score)**

The approach assigns 70% weight to product similarity and 30% weight to popularity.

### 3.6 Dataset Information

Provides information about the dataset, including its structure, columns, sample transaction records, and data quality information.

## 4. Dataset Information

The project uses historical retail transaction data.

Important dataset columns include:

| Column      | Description                    |
| ----------- | ------------------------------ |
| InvoiceNo   | Transaction invoice number     |
| StockCode   | Product identification code    |
| Description | Product description            |
| Quantity    | Number of units purchased      |
| InvoiceDate | Transaction date and time      |
| UnitPrice   | Price per unit                 |
| CustomerID  | Customer identification number |
| Country     | Customer's country             |
| TotalAmount | Calculated transaction amount  |

The transaction amount is calculated using:

`TotalAmount = Quantity × UnitPrice`

The project contains raw and processed dataset files in the `Dataset/` directory.

### Dataset Directories

- `Dataset/raw/` – Original retail transaction dataset.
- `Dataset/processed/` – Cleaned transaction data and analytical output files.

## 5. Project Structure

```text
Shopper_Spectrum_CE738/
│
├── Dataset/
│   ├── raw/
│   └── processed/
│
├── Source_Code/
│   ├── 01_Data_Inspection/
│   ├── 02_Data_Quality/
│   ├── 03_Data_Preprocessing/
│   ├── 04_RFM_Analysis/
│   ├── 05_RFM_Visualization/
│   ├── 06_Customer_Segmentation/
│   ├── 07_Product_Recommendation/
│   ├── 08_Hybrid_Recommendation/
│   ├── dashboard/
│   └── eda/
│
├── DFD_Diagrams/
├── ER_Diagram/
├── UML_Diagrams/
├── Screenshots/
├── Visualizations/
│
├── Shopper_Spectrum_CIE1_Report.docx
├── requirements.txt
├── .gitignore
└── README.md
```

The repository also contains supporting diagrams, screenshots, visualizations, and project documentation in their respective directories.

## 6. Installation and Setup

### Prerequisites

Ensure that the following software is installed:

- Python 3.9 or later.
- pip package manager.
- Git.
- Visual Studio Code or another Python development environment.

### Step 1: Clone the Repository

```bash
git clone https://github.com/abiswal430/Shopper-Spectrum-Analytics.git
```

### Step 2: Navigate to the Project Directory

```bash
cd Shopper-Spectrum-Analytics
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Generate the Product Similarity Matrix

Before launching the dashboard, generate the product similarity matrix:

```powershell
python Source_Code/07_Product_Recommendation/product_recommendation.py
```

This script generates:

`Dataset/processed/product_similarity.csv`

The generated similarity matrix is excluded from GitHub because its file size exceeds GitHub's 100 MiB individual file limit.

It must be generated locally before launching the dashboard.

### Step 7: Run the Streamlit Application

```powershell
streamlit run Source_Code/dashboard/app.py
```

The application will normally be available at:

`http://localhost:8501`

## 7. Project Workflow

The Shopper Spectrum application follows a structured data analytics and recommendation workflow.

### Step 1: Data Inspection

The raw retail transaction dataset is inspected to understand its structure, columns, data types, and overall characteristics.

### Step 2: Data Quality Assessment

The dataset is examined for missing values, invalid records, and other data quality issues.

### Step 3: Data Preprocessing

The transaction data is cleaned and transformed into a suitable format for exploratory analysis and machine learning.

### Step 4: Exploratory Data Analysis

Exploratory Data Analysis is performed to identify sales trends, popular products, customer activity, and purchasing patterns.

### Step 5: RFM Analysis

Customer Recency, Frequency, and Monetary values are calculated to evaluate purchasing behavior.

### Step 6: Customer Segmentation

The RFM features are standardized and processed using K-Means clustering to group customers into segments.

### Step 7: Product Similarity Calculation

A customer-product purchase matrix is constructed, and cosine similarity is used to calculate product similarity.

### Step 8: Hybrid Product Recommendation

Product similarity and popularity scores are combined using the hybrid recommendation formula.

### Step 9: Interactive Dashboard

The Streamlit dashboard presents analytical results, customer segments, product recommendations, and retail insights through interactive visualizations.

## 8. RFM Analysis and Customer Segmentation

RFM analysis is used to evaluate customers based on their transaction history.

The three RFM metrics are:

- **Recency:** Measures how recently a customer purchased a product.
- **Frequency:** Measures how frequently a customer makes purchases.
- **Monetary:** Measures the total monetary value of a customer's purchases.

After calculating the RFM metrics, the features are standardized and supplied to the K-Means clustering algorithm.

K-Means groups customers according to similarities in their RFM characteristics.

The current project implementation uses two clusters to represent different customer purchasing patterns.

## 9. Hybrid Product Recommendation Methodology

Shopper Spectrum implements a hybrid recommendation approach that combines product similarity and popularity.

### 9.1 Product Similarity

A customer-product purchase matrix is constructed using historical transaction information.

Cosine similarity is applied to calculate the similarity between products based on purchasing patterns.

### 9.2 Product Popularity

Popularity is considered to incorporate overall product demand into the recommendation process.

### 9.3 Hybrid Scoring

The two components are combined using the following formula:

**Hybrid Score = (0.70 × Similarity Score) + (0.30 × Popularity Score)**

The resulting hybrid score is used to rank product recommendations.

## 10. Important Implementation Notes

- The application uses historical retail transaction data for analytical purposes.
- The dashboard is developed using Streamlit.
- Customer segmentation is implemented using RFM features and K-Means clustering.
- The current K-Means implementation uses two clusters.
- Product similarity is calculated using cosine similarity.
- The hybrid recommendation method combines similarity and popularity scores.
- The generated product similarity matrix is excluded from GitHub because it exceeds the individual file size limit.
- Generate the similarity matrix locally before launching the dashboard.
- A separate production database server and Flask REST API are not part of the current implementation.

## 11. Project Limitations and Future Enhancements

Although Shopper Spectrum provides customer analytics and product recommendations, several improvements can be explored in future versions.

Potential enhancements include:

- Integrating a dedicated database management system.
- Developing REST API endpoints.
- Exploring more advanced recommendation algorithms.
- Supporting larger datasets and more advanced analytics.
- Introducing real-time transaction processing.
- Improving customer segmentation techniques.
- Enhancing dashboard functionality and deployment.
- Optimizing recommendation generation and storage.

## 12. Author

**Arjya Keshari Biswal**

B.Tech – Computer Engineering  
RK University, Rajkot, Gujarat, India

**GitHub:** [abiswal430](https://github.com/abiswal430)

**Repository:** [Shopper-Spectrum-Analytics](https://github.com/abiswal430/Shopper-Spectrum-Analytics)

---

_Shopper Spectrum is an academic project focused on retail data analytics, customer segmentation, customer behavior analysis, and product recommendation._
