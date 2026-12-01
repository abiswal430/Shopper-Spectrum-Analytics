import streamlit as st
import pandas as pd
import os
import plotly.express as px

from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score

# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Shopper Spectrum",
    page_icon="🛒",
    layout="wide"
)


# ============================================================
# PROJECT PATHS
# ============================================================

PROJECT_ROOT = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "..",
        ".."
    )
)

RFM_PATH = os.path.join(
    PROJECT_ROOT,
    "Dataset",
    "processed",
    "customer_rfm.csv"
)

SEGMENT_PATH = os.path.join(
    PROJECT_ROOT,
    "Dataset",
    "processed",
    "customer_segments.csv"
)

CLEANED_DATA_PATH = os.path.join(
    PROJECT_ROOT,
    "Dataset",
    "processed",
    "cleaned_online_retail.csv"
)

SIMILARITY_PATH = os.path.join(
    PROJECT_ROOT,
    "Dataset",
    "processed",
    "product_similarity.csv"
)


# ============================================================
# LOAD DATA
# ============================================================

@st.cache_data
def load_data():

    rfm = pd.read_csv(
        RFM_PATH
    )

    segments = pd.read_csv(
        SEGMENT_PATH
    )

    cleaned = pd.read_csv(
        CLEANED_DATA_PATH,
        low_memory=False
    )

    similarity = pd.read_csv(
        SIMILARITY_PATH,
        index_col=0,
        low_memory=False
    )

    similarity.index = similarity.index.astype(str)
    similarity.columns = similarity.columns.astype(str)

    return (
        rfm,
        segments,
        cleaned,
        similarity
    )


try:

    rfm, segments, cleaned, similarity = load_data()

except Exception as e:

    st.error(
        "Unable to load project datasets."
    )

    st.exception(e)

    st.stop()


# ============================================================
# PROJECT HEADER
# ============================================================

st.title(
    "Shopper Spectrum"
)

st.subheader(
    "Intelligent Customer Segmentation, Hybrid Recommendation, "
    "and Customer Behavior Analytics Platform"
)

st.markdown(
    """
This dashboard presents customer behavior analytics using
**RFM Analysis**, **K-Means Customer Segmentation**,
**Exploratory Data Analysis**, and a **Hybrid Product
Recommendation System**.

The hybrid recommendation approach combines customer purchasing
similarity with product popularity to produce more balanced
product recommendations.
"""
)

st.divider()


# ============================================================
# SIDEBAR NAVIGATION
# ============================================================

st.sidebar.title(
    "Shopper Spectrum"
)

page = st.sidebar.radio(
    "Select Module",
    [
        "Dashboard",
        "EDA",
        "Customer Segmentation",
        "RFM Analysis",
        "Hybrid Recommendation",
        "Dataset Information"
    ]
)

# ============================================================
# DASHBOARD
# ============================================================

if page == "Dashboard":

    st.header(
        "Project Dashboard"
    )

    # --------------------------------------------------------
    # KEY PROJECT METRICS
    # --------------------------------------------------------

    total_customers = (
        rfm["CustomerID"].nunique()
    )

    total_products = (
        cleaned["StockCode"].nunique()
    )

    total_transactions = (
    cleaned["InvoiceNo"].nunique()
)

    total_sales = (
        cleaned["TotalAmount"].sum()
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Customers",
        f"{total_customers:,}"
    )

    col2.metric(
        "Total Products",
        f"{total_products:,}"
    )

    col3.metric(
        "Total Orders",
        f"{total_transactions:,}"
    )

    col4.metric(
        "Total Sales",
        f"₹{total_sales:,.2f}"
    )

    st.divider()

    # --------------------------------------------------------
    # CUSTOMER SEGMENT DISTRIBUTION
    # --------------------------------------------------------

    st.subheader(
        "Customer Segment Distribution"
    )

    if "Segment" in segments.columns:

        segment_counts = (
            segments["Segment"]
            .value_counts()
            .reset_index()
        )

        segment_counts.columns = [
            "Segment",
            "Customers"
        ]

        fig = px.bar(
            segment_counts,
            x="Customers",
            y="Segment",
            orientation="h",
            text="Customers",
            color="Segment"
        )

        fig.update_layout(
            showlegend=False,
            yaxis_title="",
            xaxis_title="Number of Customers"
        )

        fig.update_traces(
            textposition="outside"
        )

        st.plotly_chart(
            fig,
            key="customer_segment_distribution_chart"
        )

        # ----------------------------------------------------
        # CUSTOMER SEGMENT SUMMARY
        # ----------------------------------------------------

        st.subheader(
            "Customer Segment Summary"
        )

        summary = (
            segments.groupby("Segment")
            .agg(
                Customers=("CustomerID", "nunique"),
                Avg_Recency=("Recency", "mean"),
                Avg_Frequency=("Frequency", "mean"),
                Avg_Monetary=("Monetary", "mean")
            )
            .reset_index()
        )

        summary["Avg_Recency"] = (
            summary["Avg_Recency"]
            .round(2)
        )

        summary["Avg_Frequency"] = (
            summary["Avg_Frequency"]
            .round(2)
        )

        summary["Avg_Monetary"] = (
            summary["Avg_Monetary"]
            .round(2)
        )

        st.dataframe(
            summary,
            hide_index=True,
            key="customer_segment_summary"
        )

    else:

        st.warning(
            "Segment column was not found in "
            "customer_segments.csv"
        )


# ============================================================
# EXPLORATORY DATA ANALYSIS
# ============================================================

elif page == "EDA":

    st.header("Exploratory Data Analysis")

    st.subheader("Dataset Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Records",
        f"{len(cleaned):,}"
    )

    col2.metric(
        "Unique Customers",
        f"{cleaned['CustomerID'].nunique():,}"
    )

    col3.metric(
        "Unique Products",
        f"{cleaned['StockCode'].nunique():,}"
    )

    col4.metric(
        "Countries",
        f"{cleaned['Country'].nunique():,}"
    )

    st.divider()

    # --------------------------------------------------------
    # TOP 10 COUNTRIES BY UNIQUE TRANSACTIONS
    # --------------------------------------------------------

    st.subheader(
        "Top 10 Countries by Number of Orders"
    )

    country_counts = (
        cleaned.groupby("Country")["InvoiceNo"]
        .nunique()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    country_counts.columns = [
        "Country",
        "Orders"
    ]

    fig_country = px.bar(
        country_counts,
        x="Orders",
        y="Country",
        orientation="h",
        text="Orders",
        title="Top 10 Countries by Orders"
    )

    fig_country.update_yaxes(
        autorange="reversed"
    )

    fig_country.update_layout(
        yaxis_title="",
        xaxis_title="Number of Orders"
    )

    fig_country.update_traces(
        textposition="outside"
    )

    st.plotly_chart(
        fig_country,
        key="top_countries_by_orders_chart"
    )

    st.divider()

    # --------------------------------------------------------
    # TOP 10 PRODUCTS BY QUANTITY SOLD
    # --------------------------------------------------------

    st.subheader(
        "Top 10 Products by Quantity Sold"
    )

    product_quantity = (
        cleaned.groupby("Description")["Quantity"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    product_quantity.columns = [
        "Description",
        "Quantity"
    ]

    fig_products = px.bar(
        product_quantity,
        x="Quantity",
        y="Description",
        orientation="h",
        text="Quantity",
        title="Top 10 Products by Quantity Sold"
    )

    fig_products.update_yaxes(
        autorange="reversed"
    )

    fig_products.update_traces(
        textposition="outside"
    )

    fig_products.update_layout(
        yaxis_title="",
        xaxis_title="Quantity Sold"
    )

    st.plotly_chart(
        fig_products,
        key="top_products_by_quantity_chart"
    )

    st.divider()

    # --------------------------------------------------------
    # TOP 10 COUNTRIES BY SALES
    # --------------------------------------------------------

    st.subheader(
        "Top 10 Countries by Sales"
    )

    country_sales = (
        cleaned.groupby("Country")["TotalAmount"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    country_sales.columns = [
        "Country",
        "Sales"
    ]

    fig_sales = px.bar(
        country_sales,
        x="Sales",
        y="Country",
        orientation="h",
        text="Sales",
        title="Top 10 Countries by Sales"
    )

    fig_sales.update_yaxes(
        autorange="reversed"
    )

    fig_sales.update_traces(
        texttemplate="₹%{x:,.0f}",
        textposition="outside",
        cliponaxis=False
    )

    fig_sales.update_layout(
        yaxis_title="",
        xaxis_title="Total Sales (₹)",
        margin=dict(r=120)
    )

    st.plotly_chart(
        fig_sales,
        key="top_countries_by_sales_chart"
    )

    st.divider()

    # --------------------------------------------------------
    # UNIT PRICE DISTRIBUTION
    # --------------------------------------------------------

    st.subheader(
        "Unit Price Distribution"
    )

    price_data = cleaned["UnitPrice"].dropna()

    fig_price = px.histogram(
        price_data,
        x="UnitPrice",
        nbins=30,
        title="Unit Price Distribution"
    )

    fig_price.update_layout(
        xaxis_title="Unit Price (₹)",
        yaxis_title="Number of Records"
    )

    st.plotly_chart(
        fig_price,
        key="unit_price_distribution_chart"
    )

    st.divider()

    # --------------------------------------------------------
    # MONTHLY SALES TREND
    # --------------------------------------------------------

    st.subheader(
        "Monthly Sales Trend"
    )

    monthly_sales = (
        cleaned.assign(
            InvoiceDate=pd.to_datetime(
                cleaned["InvoiceDate"],
                errors="coerce"
            )
        )
        .dropna(
            subset=["InvoiceDate"]
        )
        .assign(
            Month=lambda df:
                df["InvoiceDate"]
                .dt.to_period("M")
                .astype(str)
        )
        .groupby("Month")["TotalAmount"]
        .sum()
        .reset_index()
    )

    fig_monthly = px.line(
        monthly_sales,
        x="Month",
        y="TotalAmount",
        markers=True,
        title="Monthly Sales Trend"
    )

    fig_monthly.update_traces(
        hovertemplate=(
            "Month: %{x}"
            "<br>Sales: ₹%{y:,.2f}"
            "<extra></extra>"
        )
    )

    fig_monthly.update_layout(
        xaxis_title="Month",
        yaxis_title="Total Sales (₹)"
    )

    st.plotly_chart(
        fig_monthly,
        key="monthly_sales_trend_chart"
    )

    st.divider()

    # --------------------------------------------------------
    # TOP 10 PRODUCTS BY SALES
    # --------------------------------------------------------

    st.subheader(
        "Top 10 Products by Sales"
    )

    product_sales = (
        cleaned.groupby("Description")["TotalAmount"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    product_sales.columns = [
        "Description",
        "Sales"
    ]

    fig_product_sales = px.bar(
        product_sales,
        x="Sales",
        y="Description",
        orientation="h",
        text="Sales",
        title="Top 10 Products by Sales"
    )

    fig_product_sales.update_yaxes(
        autorange="reversed"
    )

    fig_product_sales.update_traces(
        texttemplate="₹%{x:,.0f}",
        textposition="outside",
        cliponaxis=False
    )

    fig_product_sales.update_layout(
        yaxis_title="",
        xaxis_title="Total Sales (₹)",
        margin=dict(r=120)
    )

    st.plotly_chart(
        fig_product_sales,
        key="top_products_by_sales_chart"
    )

    st.divider()

    # --------------------------------------------------------
    # ORDER VALUE DISTRIBUTION
    # --------------------------------------------------------

    st.subheader(
        "Order Value Distribution"
    )

    order_values = (
        cleaned.groupby("InvoiceNo")["TotalAmount"]
        .sum()
        .dropna()
    )

    fig_order_value = px.histogram(
        order_values,
        x=order_values,
        nbins=30,
        title="Order Value Distribution"
    )

    fig_order_value.update_layout(
        xaxis_title="Order Value (₹)",
        yaxis_title="Number of Orders"
    )

    st.plotly_chart(
        fig_order_value,
        key="order_value_distribution_chart"
    )

    st.divider()

    # --------------------------------------------------------
    # QUANTITY DISTRIBUTION
    # --------------------------------------------------------

    st.subheader(
        "Quantity Distribution"
    )

    quantity_data = (
        cleaned["Quantity"]
        .dropna()
    )

    fig_quantity = px.histogram(
        quantity_data,
        x="Quantity",
        nbins=30,
        title="Quantity Distribution"
    )

    fig_quantity.update_layout(
        xaxis_title="Quantity",
        yaxis_title="Number of Records"
    )

    st.plotly_chart(
        fig_quantity,
        key="quantity_distribution_chart"
    )

    st.divider()

    # --------------------------------------------------------
    # SALES BY DAY OF WEEK
    # --------------------------------------------------------

    st.subheader(
        "Sales by Day of Week"
    )

    day_sales_data = cleaned.copy()

    day_sales_data["InvoiceDate"] = pd.to_datetime(
        day_sales_data["InvoiceDate"],
        errors="coerce"
    )

    day_sales_data = (
        day_sales_data
        .dropna(subset=["InvoiceDate"])
    )

    day_sales_data["DayOfWeek"] = (
        day_sales_data["InvoiceDate"]
        .dt.day_name()
    )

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
        day_sales_data
        .groupby("DayOfWeek")["TotalAmount"]
        .sum()
        .reindex(day_order)
        .reset_index()
    )

    day_sales.columns = [
        "Day",
        "Sales"
    ]

    fig_day_sales = px.bar(
        day_sales,
        x="Day",
        y="Sales",
        text="Sales",
        title="Sales by Day of Week"
    )

    fig_day_sales.update_traces(
        texttemplate="₹%{y:,.0f}",
        textposition="outside"
    )

    fig_day_sales.update_layout(
        xaxis_title="Day of Week",
        yaxis_title="Total Sales (₹)"
    )

    st.plotly_chart(
        fig_day_sales,
        key="sales_by_day_of_week_chart"
    )

    st.divider()

    # --------------------------------------------------------
    # MONTHLY ORDER COUNT
    # --------------------------------------------------------

    st.subheader(
        "Monthly Order Count"
    )

    monthly_orders_data = cleaned.copy()

    monthly_orders_data["InvoiceDate"] = pd.to_datetime(
        monthly_orders_data["InvoiceDate"],
        errors="coerce"
    )

    monthly_orders_data = (
        monthly_orders_data
        .dropna(subset=["InvoiceDate"])
    )

    monthly_orders_data["Month"] = (
        monthly_orders_data["InvoiceDate"]
        .dt.to_period("M")
        .astype(str)
    )

    monthly_orders = (
        monthly_orders_data
        .groupby("Month")["InvoiceNo"]
        .nunique()
        .reset_index()
    )

    monthly_orders.columns = [
        "Month",
        "Orders"
    ]

    fig_monthly_orders = px.line(
        monthly_orders,
        x="Month",
        y="Orders",
        markers=True,
        title="Monthly Order Count"
    )

    fig_monthly_orders.update_traces(
        hovertemplate=(
            "Month: %{x}"
            "<br>Orders: %{y:,}"
            "<extra></extra>"
        )
    )

    fig_monthly_orders.update_layout(
        xaxis_title="Month",
        yaxis_title="Number of Orders"
    )

    st.plotly_chart(
        fig_monthly_orders,
        key="monthly_orders_chart"
    )

    st.divider()

    # --------------------------------------------------------
    # CUSTOMER SALES DISTRIBUTION
    # --------------------------------------------------------

    st.subheader(
        "Customer Sales Distribution"
    )

    customer_sales = (
        cleaned.groupby("CustomerID")["TotalAmount"]
        .sum()
        .dropna()
    )

    fig_customer_sales = px.histogram(
        customer_sales,
        x=customer_sales,
        nbins=30,
        title="Customer Sales Distribution"
    )

    fig_customer_sales.update_layout(
        xaxis_title="Customer Total Spending (₹)",
        yaxis_title="Number of Customers"
    )

    st.plotly_chart(
        fig_customer_sales,
        key="customer_sales_distribution_chart"
    )

# ============================================================
# CUSTOMER SEGMENTATION
# ============================================================
elif page == "Customer Segmentation":
    st.header("Customer Segmentation")

    if "Segment" in segments.columns:

        segment_counts = (
            segments["Segment"].value_counts().reset_index()
        )

        segment_counts.columns = [
            "Segment",
            "Customers"
        ]

        fig = px.bar(
            segment_counts,
            x="Customers",
            y="Segment",
            orientation="h",
            text="Customers",
            title="Customer Segment Distribution"
        )

        fig.update_layout(
            yaxis_title="",
            xaxis_title="Number of Customers",
            yaxis={
                "categoryorder": "total ascending"
            },
            margin=dict(
                l=20,
                r=40,
                t=60,
                b=20
            )
        )

        fig.update_traces(
            textposition="outside"
        )

        st.plotly_chart(
            fig,
            key="customer_segment_distribution_chart"
        )

        st.subheader("Segment Details")

        st.dataframe(
            segment_counts,
            key="segment_counts",
            hide_index=True
        )

        st.subheader("Customer Segment Profiles")

        profile = (
            segments.groupby("Segment")
            .agg(
                Customers=("CustomerID", "count"),
                Recency=("Recency", "mean"),
                Frequency=("Frequency", "mean"),
                Monetary=("Monetary", "mean")
            )
            .reset_index()
        )

        profile["Monetary"] = (
            profile["Monetary"].round(2)
        )

        profile["Recency"] = (
            profile["Recency"].round(2)
        )

        profile["Frequency"] = (
            profile["Frequency"].round(2)
        )

        st.dataframe(
            profile,
            key="segment_profiles",
            hide_index=True
        )

        # ----------------------------------------------------
        # K-MEANS CLUSTERING EVALUATION
        # ----------------------------------------------------

        st.subheader("K-Means Clustering Evaluation")

        try:
            evaluation_data = rfm[
                [
                    "CustomerID",
                    "Recency",
                    "Frequency",
                    "Monetary"
                ]
            ].copy()

            evaluation_data = evaluation_data.merge(
                segments[
                    [
                        "CustomerID",
                        "Segment"
                    ]
                ],
                on="CustomerID",
                how="inner"
            )

            evaluation_data = evaluation_data.dropna(
                subset=[
                    "Recency",
                    "Frequency",
                    "Monetary",
                    "Segment"
                ]
            )

            rfm_features = evaluation_data[
                [
                    "Recency",
                    "Frequency",
                    "Monetary"
                ]
            ]

            segment_labels = evaluation_data["Segment"]

            scaler = StandardScaler()

            rfm_scaled = scaler.fit_transform(
                rfm_features
            )

            number_of_segments = (
                segment_labels.nunique()
            )

            if (
                number_of_segments >= 2
                and len(evaluation_data) > number_of_segments
            ):
                silhouette = silhouette_score(
                    rfm_scaled,
                    segment_labels
                )

                col1, col2 = st.columns(2)

                col1.metric(
                    "Number of Segments",
                    f"{number_of_segments}"
                )

                col2.metric(
                    "Silhouette Score",
                    f"{silhouette:.3f}"
                )

                st.caption(
                    "The Silhouette Score evaluates how well customers "
                    "are separated into their RFM-based segments. "
                    "The score is calculated using standardized "
                    "Recency, Frequency, and Monetary features."
                )

            else:
                st.warning(
                    "Silhouette Score cannot be calculated because "
                    "at least two valid customer segments are required."
                )

        except Exception as e:
            st.error(
                "Unable to calculate the K-Means evaluation metric."
            )
            st.exception(e)

    else:
        st.warning(
            "Segment column was not found in customer_segments.csv"
        )

# ============================================================
# RFM ANALYSIS
# ============================================================

elif page == "RFM Analysis":

    st.header(
        "RFM Analysis"
    )

    st.markdown(
        """
**RFM** represents:

- **Recency** – How recently the customer purchased
- **Frequency** – How often the customer purchased
- **Monetary** – How much the customer spent
"""
    )

    # --------------------------------------------------------
    # RFM SUMMARY METRICS
    # --------------------------------------------------------

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Average Recency",
        f"{rfm['Recency'].mean():.2f} days"
    )

    col2.metric(
        "Average Frequency",
        f"{rfm['Frequency'].mean():.2f}"
    )

    col3.metric(
        "Average Monetary",
        f"₹{rfm['Monetary'].mean():,.2f}"
    )

    st.divider()

    # --------------------------------------------------------
    # RFM CUSTOMER DATA
    # --------------------------------------------------------

    st.subheader(
        "RFM Customer Data"
    )

    st.dataframe(
        rfm.head(100),
        key="rfm_customer_data",
        hide_index=True

    )

    st.divider()

    # --------------------------------------------------------
    # RECENCY DISTRIBUTION
    # --------------------------------------------------------

    st.subheader(
        "Recency Distribution"
    )

    recency_distribution = (
        rfm["Recency"]
        .value_counts()
        .sort_index()
        .head(50)
        .reset_index()
    )

    recency_distribution.columns = [
        "Recency",
        "Customers"
    ]

    fig_recency = px.bar(
        recency_distribution,
        x="Recency",
        y="Customers",
        text="Customers",
        title="Customer Recency Distribution"
    )

    fig_recency.update_traces(
        textposition="outside"
    )

    fig_recency.update_layout(
        xaxis_title="Recency (Days)",
        yaxis_title="Number of Customers"
    )

    st.plotly_chart(
        fig_recency,
        key="recency_distribution_chart"
    )

    st.divider()

    # --------------------------------------------------------
    # FREQUENCY DISTRIBUTION
    # --------------------------------------------------------

    st.subheader(
        "Frequency Distribution"
    )

    frequency_distribution = (
        rfm["Frequency"]
        .value_counts()
        .sort_index()
        .head(50)
        .reset_index()
    )

    frequency_distribution.columns = [
        "Frequency",
        "Customers"
    ]

    fig_frequency = px.bar(
        frequency_distribution,
        x="Frequency",
        y="Customers",
        text="Customers",
        title="Customer Purchase Frequency Distribution"
    )

    fig_frequency.update_traces(
        textposition="outside"
    )

    fig_frequency.update_layout(
        xaxis_title="Number of Purchases",
        yaxis_title="Number of Customers"
    )

    st.plotly_chart(
        fig_frequency,
        key="frequency_distribution_chart"
    )

    st.divider()

    # --------------------------------------------------------
    # MONETARY DISTRIBUTION
    # --------------------------------------------------------

    st.subheader(
        "Monetary Distribution"
    )

    monetary_data = (
        rfm["Monetary"]
        .dropna()
    )

    fig_monetary = px.histogram(
        monetary_data,
        x="Monetary",
        nbins=30,
        title="Customer Monetary Value Distribution"
    )

    fig_monetary.update_layout(
        xaxis_title="Customer Spending (₹)",
        yaxis_title="Number of Customers"
    )

    st.plotly_chart(
        fig_monetary,
        key="monetary_distribution_chart"
    )

    st.divider()

    # --------------------------------------------------------
    # RFM STATISTICAL SUMMARY
    # --------------------------------------------------------

    st.subheader(
        "RFM Statistical Summary"
    )

    rfm_summary = (
        rfm[
            [
                "Recency",
                "Frequency",
                "Monetary"
            ]
        ]
        .describe()
        .round(2)
    )

    st.dataframe(
        rfm_summary,
        key="rfm_statistical_summary"
    )

# ============================================================
# HYBRID RECOMMENDATION
# ============================================================

elif page == "Hybrid Recommendation":

    st.header(
        "Hybrid Product Recommendation System"
    )

    st.markdown(
        """
The hybrid recommendation system combines:

- **Collaborative Similarity** based on customer purchasing behaviour
- **Product Popularity** based on overall product demand

The final recommendation score combines both signals to provide
more balanced product recommendations.
"""
    )

    st.divider()

    # --------------------------------------------------------
    # PRODUCT SELECTION
    # --------------------------------------------------------

    st.subheader(
        "Select Product"
    )

    product_codes = (
        cleaned["StockCode"]
        .dropna()
        .astype(str)
        .unique()
        .tolist()
    )

    selected_product = st.selectbox(
        "Select a product to receive recommendations",
        product_codes
    )

    # --------------------------------------------------------
    # PRODUCT DESCRIPTION
    # --------------------------------------------------------

    selected_description = (
        cleaned.loc[
            cleaned["StockCode"].astype(str) == selected_product,
            "Description"
        ]
        .dropna()
        .astype(str)
        .iloc[0]
        if not cleaned.loc[
            cleaned["StockCode"].astype(str) == selected_product,
            "Description"
        ].dropna().empty
        else "Unknown Product"
    )

    st.info(
        f"Selected Product: {selected_product} - "
        f"{selected_description}"
    )

    st.divider()

    # --------------------------------------------------------
    # RECOMMENDATION WEIGHTS
    # --------------------------------------------------------

    st.subheader(
        "Recommendation Method"
    )

    col1, col2 = st.columns(2)

    col1.metric(
        "Collaborative Similarity",
        "70%"
    )

    col2.metric(
        "Product Popularity",
        "30%"
    )

    st.progress(
        0.70,
        text="Collaborative Similarity Weight: 70%"
    )

    st.progress(
        0.30,
        text="Product Popularity Weight: 30%"
    )

    st.divider()

    # --------------------------------------------------------
    # GENERATE HYBRID RECOMMENDATIONS
    # --------------------------------------------------------

    recommendations = pd.DataFrame()

    if selected_product in similarity.index:

        similarity_scores = (
            similarity[selected_product]
            .drop(labels=selected_product, errors="ignore")
            .sort_values(ascending=False)
        )

        # Get popularity information
        popularity_counts = (
            cleaned.assign(
            StockCode=cleaned["StockCode"].astype(str)
        )
            .groupby("StockCode")["Quantity"]
            .sum()
            .sort_values(ascending=False)

        )

        popularity_scores = (
            popularity_counts /
            popularity_counts.max()
        )

        recommendation_data = []

        for product_code, similarity_score in (
            similarity_scores.head(50).items()
        ):

            product_code = str(product_code)

            popularity_score = float(
                popularity_scores.get(
                    product_code,
                    0
                )
            )

            hybrid_score = (
                0.70 * float(similarity_score)
                +
                0.30 * popularity_score
            )

            description_rows = cleaned.loc[
                cleaned["StockCode"].astype(str)
                == product_code,
                "Description"
            ].dropna()

            description = (
                description_rows.iloc[0]
                if not description_rows.empty
                else "Unknown Product"
            )

            recommendation_data.append(
                {
                    "StockCode": product_code,
                    "Description": description,
                    "SimilarityScore": float(
                        similarity_score
                    ),
                    "PopularityScore": popularity_score,
                    "HybridScore": hybrid_score
                }
            )

        recommendations = pd.DataFrame(
            recommendation_data
        )

        recommendations = (
            recommendations
            .sort_values(
                "HybridScore",
                ascending=False
            )
            .head(5)
            .reset_index(drop=True)
        )

        recommendations.insert(
            0,
            "Rank",
            range(
                1,
                len(recommendations) + 1
            )
        )

    # --------------------------------------------------------
    # DISPLAY RECOMMENDATIONS
    # --------------------------------------------------------

    if not recommendations.empty:

        st.success(
            "Hybrid recommendations generated successfully."
        )

        st.subheader(
            "Recommended Products"
        )

        display_recommendations = (
            recommendations.copy()
        )

        display_recommendations[
            "SimilarityScore"
        ] = display_recommendations[
            "SimilarityScore"
        ].round(4)

        display_recommendations[
            "PopularityScore"
        ] = display_recommendations[
            "PopularityScore"
        ].round(4)

        display_recommendations[
            "HybridScore"
        ] = display_recommendations[
            "HybridScore"
        ].round(4)

        st.dataframe(
            display_recommendations,
            hide_index=True,
            key="hybrid_recommendations"
        )

        # ----------------------------------------------------
        # TOP RECOMMENDATION
        # ----------------------------------------------------

        top_product = recommendations.iloc[0]

        st.subheader(
            "Top Recommendation"
        )

        st.success(
            f"#{int(top_product['Rank'])} "
            f"{top_product['StockCode']} - "
            f"{top_product['Description']}"
        )

        st.write(
            f"Hybrid Score: "
            f"{top_product['HybridScore']:.4f}"
        )

        # ----------------------------------------------------
        # HYBRID SCORE CHART
        # ----------------------------------------------------

        st.subheader(
            "Recommendation Score Comparison"
        )

        score_data = recommendations[
            [
                "Rank",
                "StockCode",
                "Description",
                "SimilarityScore",
                "PopularityScore",
                "HybridScore"
            ]
        ].copy()

        score_long = score_data.melt(
            id_vars=[
                "Rank",
                "StockCode",
                "Description"],
            value_vars=["SimilarityScore",
                        "PopularityScore",
                        "HybridScore"],
            var_name="ScoreType",
            value_name="Score"
        )

        fig_recommendation = px.bar(
            score_long,
            x="Rank",
            y="Score",
            color="ScoreType",
            barmode="group",
            text="Score",
            title="Hybrid Recommendation Scores",
            hover_data=[
                "StockCode",
                "Description"
            ]
        )

        fig_recommendation.update_traces(
            texttemplate="%{text:.4f}",
            textposition="outside"
        )

        fig_recommendation.update_layout(
            xaxis_title="Recommended Rank",
            yaxis_title="Score",
            legend_title="Score Type",
            xaxis=dict(
                dtick=1
            )
        )

        st.plotly_chart(
            fig_recommendation,
            key="hybrid_recommendation_score_chart"
        )

        # ----------------------------------------------------
        # FORMULA
        # ----------------------------------------------------

        st.subheader(
            "Hybrid Recommendation Formula"
        )

        st.markdown(
            """
### Hybrid Score

**Hybrid Score = (0.70 × Similarity Score) + 
(0.30 × Popularity Score)**

The system gives greater importance to customer purchasing
similarity while still considering overall product popularity.
"""
        )

    else:

        st.warning(
            "No recommendations could be generated for the "
            "selected product."
        )

# ============================================================
# DATASET INFORMATION
# ============================================================

elif page == "Dataset Information":

    st.header(
        "Dataset Information"
    )

    # --------------------------------------------------------
    # DATASET OVERVIEW
    # --------------------------------------------------------

    st.subheader(
        "Dataset Overview"
    )

    total_records = len(cleaned)

    total_columns = len(
        cleaned.columns
    )

    unique_customers = (
        cleaned["CustomerID"]
        .nunique()
    )

    unique_products = (
        cleaned["StockCode"]
        .nunique()
    )

    total_countries = (
        cleaned["Country"]
        .nunique()
    )

    total_sales = (
        cleaned["TotalAmount"]
        .sum()
    )

    # --------------------------------------------------------
    # DATE RANGE
    # --------------------------------------------------------

    invoice_dates = pd.to_datetime(
        cleaned["InvoiceDate"],
        errors="coerce"
    )

    min_date = invoice_dates.min()
    max_date = invoice_dates.max()

    # --------------------------------------------------------
    # METRICS
    # --------------------------------------------------------

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Records",
        f"{total_records:,}"
    )

    col2.metric(
        "Columns",
        f"{total_columns:,}"
    )

    col3.metric(
        "Unique Customers",
        f"{unique_customers:,}"
    )

    col4.metric(
        "Unique Products",
        f"{unique_products:,}"
    )

    col5, col6, col7 = st.columns(3)

    col5.metric(
        "Countries",
        f"{total_countries:,}"
    )

    col6.metric(
        "Total Sales",
        f"₹{total_sales:,.2f}"
    )

    if pd.notna(min_date) and pd.notna(max_date):

        col7.metric(
            "Data Period",
            f"{min_date:%d %b %Y} - "
            f"{max_date:%d %b %Y}"
        )

    else:

        col7.metric(
            "Data Period",
            "Not Available"
        )

    st.divider()

    # --------------------------------------------------------
    # DATASET COLUMNS
    # --------------------------------------------------------

    st.subheader(
        "Dataset Columns"
    )

    column_information = pd.DataFrame(
        {
            "Column": cleaned.columns,
            "Data Type": [
                str(dtype)
                for dtype in cleaned.dtypes
            ],
            "Non-Null Values": [
                cleaned[column].notna().sum()
                for column in cleaned.columns
            ],
            "Missing Values": [
                cleaned[column].isna().sum()
                for column in cleaned.columns
            ]
        }
    )

    st.dataframe(
        column_information,
        hide_index=True
    )

    st.divider()

    # --------------------------------------------------------
    # MISSING VALUE ANALYSIS
    # --------------------------------------------------------

    st.subheader(
        "Missing Value Analysis"
    )

    missing_values = (
        cleaned.isna()
        .sum()
        .reset_index()
    )

    missing_values.columns = [
        "Column",
        "Missing Values"
    ]

    missing_values = (
        missing_values
        .sort_values(
            "Missing Values",
            ascending=False
        )
        .reset_index(drop=True)
    )

    if missing_values["Missing Values"].sum() == 0:

        st.success(
            "No missing values were found "
            "in the cleaned dataset."
        )

    else:

        st.dataframe(
            missing_values,
            hide_index=True
        )

    st.divider()

    # --------------------------------------------------------
    # DATASET SAMPLE
    # --------------------------------------------------------

    st.subheader(
        "Sample Data"
    )

    st.dataframe(
        cleaned.head(20),
        hide_index=True
    )

# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "Shopper Spectrum | Intelligent Customer Segmentation, "
    "Hybrid Recommendation, and Customer Behavior Analytics Platform"
)