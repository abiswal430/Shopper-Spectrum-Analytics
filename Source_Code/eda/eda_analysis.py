import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# ============================================================
# SHOPPER SPECTRUM - EXPLORATORY DATA ANALYSIS
# ============================================================

print("=" * 70)
print("SHOPPER SPECTRUM - EXPLORATORY DATA ANALYSIS")
print("=" * 70)


# ============================================================
# 1. PATHS
# ============================================================

BASE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)

DATA_PATH = os.path.join(
    BASE_DIR,
    "Dataset",
    "processed",
    "cleaned_online_retail.csv"
)

OUTPUT_DIR = os.path.join(
    BASE_DIR,
    "Visualizations",
    "EDA"
)

os.makedirs(OUTPUT_DIR, exist_ok=True)


# ============================================================
# 2. LOAD DATASET
# ============================================================

print("\nLoading cleaned dataset...")

df = pd.read_csv(DATA_PATH)

print(f"Rows    : {len(df):,}")
print(f"Columns : {len(df.columns)}")


# ============================================================
# 3. DATA PREPARATION
# ============================================================

print("\nPreparing data...")

df["InvoiceDate"] = pd.to_datetime(
    df["InvoiceDate"],
    errors="coerce"
)

df["TotalAmount"] = pd.to_numeric(
    df["TotalAmount"],
    errors="coerce"
)

df["Quantity"] = pd.to_numeric(
    df["Quantity"],
    errors="coerce"
)

df["UnitPrice"] = pd.to_numeric(
    df["UnitPrice"],
    errors="coerce"
)

df = df.dropna(
    subset=[
        "InvoiceDate",
        "TotalAmount",
        "Quantity",
        "UnitPrice"
    ]
)

print(f"Usable rows: {len(df):,}")


# ============================================================
# 4. BASIC INFORMATION
# ============================================================

print("\n" + "=" * 70)
print("BASIC DATASET INFORMATION")
print("=" * 70)

print("\nDate range:")
print("From:", df["InvoiceDate"].min())
print("To  :", df["InvoiceDate"].max())

print("\nUnique customers:", df["CustomerID"].nunique())
print("Unique products :", df["StockCode"].nunique())
print("Unique countries:", df["Country"].nunique())

print("\nTotal sales value: ₹{:,.2f}".format(
    df["TotalAmount"].sum()
))


# ============================================================
# 5. MONTHLY SALES TREND
# ============================================================

print("\nGenerating monthly sales trend...")

monthly_sales = (
    df.set_index("InvoiceDate")
      .resample("ME")["TotalAmount"]
      .sum()
)

plt.figure(figsize=(12, 6))
monthly_sales.plot(marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales Amount (₹)")
plt.xticks(rotation=45)
plt.tight_layout()

path = os.path.join(
    OUTPUT_DIR,
    "01_monthly_sales_trend.png"
)

plt.savefig(path, dpi=300)
plt.close()

print("Saved:", path)


# ============================================================
# 6. TOP 10 PRODUCTS BY SALES
# ============================================================

print("\nGenerating top 10 products by sales...")

top_products = (
    df.groupby("Description")["TotalAmount"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
      .sort_values()
)

plt.figure(figsize=(10, 6))
top_products.plot(kind="barh")
plt.title("Top 10 Products by Sales")
plt.xlabel("Sales Amount (₹)")
plt.ylabel("Product")
plt.tight_layout()

path = os.path.join(
    OUTPUT_DIR,
    "02_top_10_products_by_sales.png"
)

plt.savefig(path, dpi=300)
plt.close()

print("Saved:", path)


# ============================================================
# 7. TOP 10 PRODUCTS BY QUANTITY
# ============================================================

print("\nGenerating top 10 products by quantity...")

top_quantity = (
    df.groupby("Description")["Quantity"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
      .sort_values()
)

plt.figure(figsize=(10, 6))
top_quantity.plot(kind="barh")
plt.title("Top 10 Products by Quantity Sold")
plt.xlabel("Quantity Sold")
plt.ylabel("Product")
plt.tight_layout()

path = os.path.join(
    OUTPUT_DIR,
    "03_top_10_products_by_quantity.png"
)

plt.savefig(path, dpi=300)
plt.close()

print("Saved:", path)


# ============================================================
# 8. TOP 10 COUNTRIES BY SALES
# ============================================================

print("\nGenerating top 10 countries by sales...")

country_sales = (
    df.groupby("Country")["TotalAmount"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
      .sort_values()
)

plt.figure(figsize=(10, 6))
country_sales.plot(kind="barh")
plt.title("Top 10 Countries by Sales")
plt.xlabel("Sales Amount (₹)")
plt.ylabel("Country")
plt.tight_layout()

path = os.path.join(
    OUTPUT_DIR,
    "04_top_10_countries_by_sales.png"
)

plt.savefig(path, dpi=300)
plt.close()

print("Saved:", path)


# ============================================================
# 9. TOP 10 COUNTRIES BY NUMBER OF ORDERS
# ============================================================

print("\nGenerating top 10 countries by orders...")

country_orders = (
    df.groupby("Country")["InvoiceNo"]
      .nunique()
      .sort_values(ascending=False)
      .head(10)
      .sort_values()
)

plt.figure(figsize=(10, 6))
country_orders.plot(kind="barh")
plt.title("Top 10 Countries by Number of Orders")
plt.xlabel("Number of Orders")
plt.ylabel("Country")
plt.tight_layout()

path = os.path.join(
    OUTPUT_DIR,
    "05_top_10_countries_by_orders.png"
)

plt.savefig(path, dpi=300)
plt.close()

print("Saved:", path)


# ============================================================
# 10. ORDER VALUE DISTRIBUTION
# ============================================================

print("\nGenerating order value distribution...")

invoice_values = (
    df.groupby("InvoiceNo")["TotalAmount"]
      .sum()
)

plt.figure(figsize=(10, 6))

sns.histplot(
    invoice_values,
    bins=50,
    kde=True
)

plt.title("Order Value Distribution")
plt.xlabel("Order Value (₹)")
plt.ylabel("Number of Orders")
plt.tight_layout()

path = os.path.join(
    OUTPUT_DIR,
    "06_order_value_distribution.png"
)

plt.savefig(path, dpi=300)
plt.close()

print("Saved:", path)


# ============================================================
# 11. QUANTITY DISTRIBUTION
# ============================================================

print("\nGenerating quantity distribution...")

quantity_data = df.loc[
    df["Quantity"] <= df["Quantity"].quantile(0.99),
    "Quantity"
]

plt.figure(figsize=(10, 6))

sns.histplot(
    quantity_data,
    bins=50,
    kde=True
)

plt.title("Quantity Distribution")
plt.xlabel("Quantity")
plt.ylabel("Number of Transactions")
plt.tight_layout()

path = os.path.join(
    OUTPUT_DIR,
    "07_quantity_distribution.png"
)

plt.savefig(path, dpi=300)
plt.close()

print("Saved:", path)


# ============================================================
# 12. UNIT PRICE DISTRIBUTION
# ============================================================

print("\nGenerating unit price distribution...")

price_data = df.loc[
    df["UnitPrice"] <= df["UnitPrice"].quantile(0.99),
    "UnitPrice"
]

plt.figure(figsize=(10, 6))

sns.histplot(
    price_data,
    bins=50,
    kde=True
)

plt.title("Unit Price Distribution")
plt.xlabel("Unit Price (₹)")
plt.ylabel("Number of Transactions")
plt.tight_layout()

path = os.path.join(
    OUTPUT_DIR,
    "08_unit_price_distribution.png"
)

plt.savefig(path, dpi=300)
plt.close()

print("Saved:", path)


# ============================================================
# 13. SALES BY DAY OF WEEK
# ============================================================

print("\nGenerating sales by day of week...")

df["DayOfWeek"] = df["InvoiceDate"].dt.day_name()

day_order = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]

day_sales = (
    df.groupby("DayOfWeek")["TotalAmount"]
      .sum()
      .reindex(day_order)
)

plt.figure(figsize=(10, 6))
day_sales.plot(kind="bar")

plt.title("Sales by Day of Week")
plt.xlabel("Day")
plt.ylabel("Sales Amount (₹)")
plt.xticks(rotation=45)
plt.tight_layout()

path = os.path.join(
    OUTPUT_DIR,
    "09_sales_by_day_of_week.png"
)

plt.savefig(path, dpi=300)
plt.close()

print("Saved:", path)


# ============================================================
# 14. MONTHLY ORDER COUNT
# ============================================================

print("\nGenerating monthly order count...")

monthly_orders = (
    df.set_index("InvoiceDate")
      .resample("ME")["InvoiceNo"]
      .nunique()
)

plt.figure(figsize=(12, 6))
monthly_orders.plot(marker="o")

plt.title("Monthly Number of Orders")
plt.xlabel("Month")
plt.ylabel("Number of Orders")
plt.xticks(rotation=45)
plt.tight_layout()

path = os.path.join(
    OUTPUT_DIR,
    "10_monthly_order_count.png"
)

plt.savefig(path, dpi=300)
plt.close()


print("Saved:", path)


# ============================================================
# 15. CUSTOMER SALES DISTRIBUTION
# ============================================================

print("\nGenerating customer sales distribution...")

customer_sales = (
    df.groupby("CustomerID")["TotalAmount"]
      .sum()
)

customer_sales_plot = customer_sales[
    customer_sales <= customer_sales.quantile(0.99)
]

plt.figure(figsize=(10, 6))

sns.histplot(
    customer_sales_plot,
    bins=50,
    kde=True
)

plt.title("Customer Sales Distribution")
plt.xlabel("Customer Sales (₹)")
plt.ylabel("Number of Customers")
plt.tight_layout()

path = os.path.join(
    OUTPUT_DIR,
    "11_customer_sales_distribution.png"
)

plt.savefig(path, dpi=300)
plt.close()

print("Saved:", path)


# ============================================================
# COMPLETION
# ============================================================

print("\n" + "=" * 70)
print("EDA COMPLETED SUCCESSFULLY")
print("=" * 70)

print("\nGenerated visualizations:")
print("1. Monthly Sales Trend")
print("2. Top 10 Products by Sales")
print("3. Top 10 Products by Quantity")
print("4. Top 10 Countries by Sales")
print("5. Top 10 Countries by Orders")
print("6. Order Value Distribution")
print("7. Quantity Distribution")
print("8. Unit Price Distribution")
print("9. Sales by Day of Week")
print("10. Monthly Order Count")
print("11. Customer Sales Distribution")

print("\nOutput folder:")
print(OUTPUT_DIR)

print("\n" + "=" * 70)