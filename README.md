# Shopper Spectrum

### Intelligent Customer Segmentation, Hybrid Recommendation, and Customer Behavior Analytics Platform

Shopper Spectrum is a Python-based retail analytics application designed to analyze historical retail transaction data, identify customer purchasing patterns, segment customers using RFM analysis and K-Means clustering, and provide product recommendations through a hybrid recommendation approach.

The project presents its analytical results through an interactive Streamlit dashboard.

## 1. Project Objectives

- Analyze historical retail transaction data.
- Understand customer purchasing behavior.
- Perform exploratory data analysis (EDA).
- Calculate Recency, Frequency, and Monetary (RFM) values.
- Segment customers using the K-Means clustering algorithm.
- Generate product recommendations using a hybrid scoring approach.
- Present analytical insights through an interactive dashboard.

## 2. Technologies Used

| Category                | Technologies       |
| ----------------------- | ------------------ |
| Programming Language    | Python             |
| Dashboard               | Streamlit          |
| Data Processing         | Pandas, NumPy      |
| Machine Learning        | Scikit-learn       |
| Data Visualization      | Plotly             |
| Development Environment | Visual Studio Code |
| Operating System        | Windows            |

## 3. Main Features

### Interactive Dashboard

Provides an overview of retail transactions and key analytical information.

### Exploratory Data Analysis

Examines the dataset to understand sales patterns, product demand, customer activity, and other transaction characteristics.

### RFM Analysis

Evaluates customers using three important metrics:

- **Recency:** Number of days since the customer's most recent purchase.
- **Frequency:** Number of unique invoices associated with the customer.
- **Monetary:** Total amount spent by the customer.

### Customer Segmentation

Uses the K-Means clustering algorithm on standardized RFM features to group customers according to their purchasing behavior.

The implementation uses K-Means with two clusters.

### Hybrid Product Recommendation

Combines purchasing-based product similarity and overall product popularity.

The hybrid recommendation score is calculated as:

**Hybrid Score = (0.70 × Similarity Score) + (0.30 × Popularity Score)**

This approach gives greater weight to product similarity while also considering overall popularity.

### Dataset Information

Provides information about the dataset, its structure, columns, and sample transaction records.

## 4. Dataset

The project works with historical retail transaction data.

Important dataset columns include:

- `InvoiceNo`
- `StockCode`
- `Description`
- `Quantity`
- `InvoiceDate`
- `UnitPrice`
- `CustomerID`
- `Country`
- `TotalAmount`

The total transaction amount is calculated using:

`TotalAmount = Quantity × UnitPrice`

The project includes raw and processed dataset files in the `Dataset/` directory.

## 5. Project Structure

```text
Shopper_Spectrum_CE738/
│
├── Dataset/
│   ├── raw/
│   └── processed/
│
├── Source_Code/
│   └── dashboard/
│       └── app.py
│
├── DFD_Diagrams/
├── ER_Diagram/
├── UML_Diagrams/
├── Screenshots/
├── Report/
├── Visualizations/
│
├── requirements.txt
├── .gitignore
└── README.md
```

Additional project documentation and diagrams are included in their respective directories.

## 6. Installation and Setup

### Prerequisites

- Python 3.9 or later
- pip
- Git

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

This script generates `Dataset/processed/product_similarity.csv` using the cleaned transaction dataset.

The generated similarity matrix is excluded from GitHub because it exceeds the 100 MB individual file limit.

### Step 7: Run the Streamlit Application

```powershell
streamlit run Source_Code/dashboard/app.py
```

The application will normally open at:

`http://localhost:8501`

## 7. Important Notes

- The application uses historical transaction data for analytical purposes.
- The dashboard is developed using Streamlit.
- Customer segmentation is implemented using RFM features and K-Means clustering.
- The hybrid recommendation approach combines similarity and popularity scores.
- The generated similarity matrix is excluded from GitHub because it exceeds the individual file size limit. Generate it locally using the instructions in Section 6 before launching the dashboard.
- A separate production database server and Flask REST API are not part of the current implementation.

## 8. Project Limitations and Future Enhancements

Potential future improvements include:

- Integrating a dedicated database.
- Developing REST API endpoints.
- Improving recommendation techniques.
- Supporting larger datasets and more advanced analytics.
- Adding real-time transaction processing.
- Enhancing dashboard functionality and deployment.

## 9. Author

**Arjya Keshari Biswal**

B.Tech – Computer Engineering  
RK University, Rajkot, Gujarat, India

**GitHub:** [abiswal430](https://github.com/abiswal430)

---

_Shopper Spectrum is an academic project focused on retail data analytics, customer segmentation, and product recommendation._
