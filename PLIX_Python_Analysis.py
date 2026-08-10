"""
PLIX Sales Analytics
====================
Purpose:
    Clean, explore and statistically analyse the PLIX-style e-commerce dataset
    before using SQL and Power BI for business reporting.

Workflow:
    1. Import datasets
    2. Validate and clean structure
    3. Exploratory business analysis
    4. Return / discount analysis
    5. Correlation analysis
    6. Hypothesis testing (Welch's independent t-test)
    7. Profit driver analysis (Linear Regression)
    8. Churn-risk classification (Random Forest)

Note:
    File paths below are local development paths. Replace them with relative
    paths (for example, "Data/Plix_Sales.csv") before publishing to GitHub.
"""

# =============================================================================
# 1. IMPORT LIBRARIES
# =============================================================================

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from scipy.stats import ttest_ind
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report


# =============================================================================
# 2. LOAD DATA
# =============================================================================
# In the project, the analysis used multiple business datasets representing
# sales, customers, products, inventory, marketing, returns and RFM analysis.

DATA_PATH = r"D:\Python_practice\Data"

sales = pd.read_csv(os.path.join(DATA_PATH, "Plix_Sales.csv"))
customers = pd.read_csv(os.path.join(DATA_PATH, "Plix_Customers.csv"))
products = pd.read_csv(os.path.join(DATA_PATH, "Plix_Products.csv"))
inventory = pd.read_csv(os.path.join(DATA_PATH, "Plix_Inventory.csv"))
marketing = pd.read_csv(os.path.join(DATA_PATH, "Plix_Marketing.csv"))
returns = pd.read_csv(os.path.join(DATA_PATH, "Plix_Returns.csv"))
rfm = pd.read_csv(os.path.join(DATA_PATH, "Customer_RFM.csv"))


# =============================================================================
# 3. STANDARDISE COLUMN NAMES
# =============================================================================

datasets = [
    sales, customers, products,
    inventory, marketing, returns, rfm
]

for df in datasets:
    df.columns = (
        df.columns
        .str.strip()
        .str.replace(" ", "_", regex=False)
        .str.replace("-", "_", regex=False)
    )


# =============================================================================
# 4. INITIAL DATA VALIDATION
# =============================================================================

dataset_names = {
    "Sales": sales,
    "Customers": customers,
    "Products": products,
    "Inventory": inventory,
    "Marketing": marketing,
    "Returns": returns,
    "RFM": rfm
}

for name, df in dataset_names.items():
    print(f"{name}: {df.shape}")
    print(df.head(3))
    print("-" * 60)

print("Sales columns:", sales.columns.tolist())
print("Customer columns:", customers.columns.tolist())
print("Returns columns:", returns.columns.tolist())


# =============================================================================
# 5. DATA QUALITY CHECKS
# =============================================================================

# Missing values
missing_values = sales.isnull().sum().sort_values(ascending=False)
print("\nMissing values in Sales:")
print(missing_values[missing_values > 0])

# Duplicate records
duplicate_count = sales.duplicated().sum()
print(f"\nDuplicate Sales records: {duplicate_count}")

# Data types
print("\nSales data types:")
print(sales.dtypes)

# Basic numerical summary
print("\nSales descriptive statistics:")
print(sales.describe())


# =============================================================================
# 6. BUSINESS ANALYSIS — REVENUE BY CUSTOMER SEGMENT
# =============================================================================

sales_customer = sales.merge(
    customers,
    on="CustomerID",
    how="left"
)

segment_revenue = (
    sales_customer
    .groupby("CustomerSegment")["GrossAmount"]
    .sum()
    .sort_values(ascending=False)
)

print("\nRevenue by Customer Segment:")
print(segment_revenue)

plt.figure(figsize=(8, 5))
segment_revenue.plot(
    kind="bar",
    color="skyblue",
    edgecolor="black"
)

plt.title("Revenue by Customer Segment", fontsize=14, fontweight="bold")
plt.xlabel("Customer Segment")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.grid(axis="y", linestyle="--", alpha=0.7)
plt.tight_layout()
plt.show()


# =============================================================================
# 7. BUSINESS ANALYSIS — TOP PRODUCTS BY PROFIT
# =============================================================================

product_profit = (
    sales
    .groupby("ProductName")["Profit"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Products by Profit:")
print(product_profit)

plt.figure(figsize=(10, 5))
product_profit.plot(kind="bar")

plt.title("Top 10 Products by Profit")
plt.xlabel("Product")
plt.ylabel("Profit")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()


# =============================================================================
# 8. BUSINESS ANALYSIS — ACQUISITION CHANNEL
# =============================================================================

channel = (
    sales
    .groupby("Customer_Acquisition_Channel")
    .agg(
        Revenue=("GrossAmount", "sum"),
        Profit=("Profit", "sum"),
        Customers=("CustomerID", "nunique")
    )
)

channel["Revenue_per_Customer"] = (
    channel["Revenue"] / channel["Customers"]
)

channel = channel.sort_values(
    "Revenue_per_Customer",
    ascending=False
)

print("\nAcquisition Channel Performance:")
print(channel)

plt.figure(figsize=(8, 6))
plt.pie(
    channel["Revenue_per_Customer"],
    labels=channel.index,
    autopct="%1.1f%%",
    startangle=140
)

plt.title("Revenue per Customer Share by Acquisition Channel")
plt.tight_layout()
plt.show()


# =============================================================================
# 9. RETURN ANALYSIS — DISCOUNT VS RETURN STATUS
# =============================================================================

returns_flag = returns[["OrderID"]].drop_duplicates().copy()
returns_flag["Returned"] = 1

sales_return = sales.merge(
    returns_flag,
    on="OrderID",
    how="left"
)

sales_return["Returned"] = (
    sales_return["Returned"]
    .fillna(0)
    .astype(int)
)

discount_return = (
    sales_return
    .groupby("Returned")["DiscountPct"]
    .mean()
)

print("\nAverage Discount by Return Status:")
print(discount_return)

plt.figure(figsize=(6, 4))
plt.bar(
    ["Not Returned", "Returned"],
    [
        discount_return.get(0, np.nan),
        discount_return.get(1, np.nan)
    ]
)

plt.title("Average Discount by Return Status")
plt.ylabel("Average Discount (%)")
plt.tight_layout()
plt.show()


# =============================================================================
# 10. CORRELATION ANALYSIS
# =============================================================================

numeric_columns = [
    "Profit",
    "DiscountPct",
    "Shipping_Fee",
    "Quantity",
    "Customer_Rating",
    "GrossAmount",
    "SellingPrice"
]

correlation_data = sales[numeric_columns].corr()

print("\nCorrelation Matrix:")
print(correlation_data)

plt.figure(figsize=(9, 7))
sns.heatmap(
    correlation_data,
    annot=True,
    fmt=".2f",
    cmap="coolwarm",
    center=0
)

plt.title("Correlation Matrix — Sales Drivers")
plt.tight_layout()
plt.show()


# =============================================================================
# 11. HYPOTHESIS TEST — DISCOUNT VS PROFIT
# =============================================================================
"""
Business hypothesis:
    Does a higher discount level correspond to a statistically different
    average profit per order?

H0 (Null Hypothesis):
    Mean profit for low-discount orders = mean profit for high-discount orders.

H1 (Alternative Hypothesis):
    Mean profit for low-discount orders != mean profit for high-discount orders.

Groups:
    Low discount  <= 10%
    High discount > 10%

Test:
    Welch's independent two-sample t-test.

Why Welch's t-test?
    It does not assume that the two groups have equal variances.
"""

low_discount = (
    sales.loc[sales["DiscountPct"] <= 10, "Profit"]
    .dropna()
)

high_discount = (
    sales.loc[sales["DiscountPct"] > 10, "Profit"]
    .dropna()
)

print("\nDiscount Hypothesis Test")
print(f"Low Discount Orders : {len(low_discount)}")
print(f"High Discount Orders: {len(high_discount)}")
print(f"Low Discount Mean Profit : {low_discount.mean():.2f}")
print(f"High Discount Mean Profit: {high_discount.mean():.2f}")

t_stat, p_value = ttest_ind(
    low_discount,
    high_discount,
    equal_var=False
)

print(f"T-statistic: {t_stat:.4f}")
print(f"P-value:     {p_value:.4f}")

alpha = 0.05

if p_value < alpha:
    print("\nDecision: Reject H0")
    print(
        "There is statistically significant evidence that "
        "average profit differs between the two discount groups."
    )
else:
    print("\nDecision: Fail to Reject H0")
    print(
        "There is not enough statistical evidence to conclude "
        "that average profit differs between the two discount groups."
    )


# =============================================================================
# 12. PROFIT DRIVER ANALYSIS — LINEAR REGRESSION
# =============================================================================

features = [
    "SellingPrice",
    "DiscountPct",
    "Quantity",
    "Shipping_Fee",
    "Customer_Rating"
]

regression_data = sales[features + ["Profit"]].dropna()

X = regression_data[features]
y = regression_data["Profit"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

linear_model = LinearRegression()
linear_model.fit(X_train, y_train)

coefficients = (
    pd.DataFrame({
        "Feature": features,
        "Coefficient": linear_model.coef_
    })
    .sort_values("Coefficient", ascending=False)
)

print("\nLinear Regression Coefficients:")
print(coefficients)

print(f"\nRegression R² (train): {linear_model.score(X_train, y_train):.3f}")
print(f"Regression R² (test):  {linear_model.score(X_test, y_test):.3f}")


# =============================================================================
# 13. CHURN RISK PREDICTION — RANDOM FOREST
# =============================================================================

rfm_features = [
    "Recency_(Days)",
    "Frequency",
    "Monetary_Value",
    "Coupon_Usage_Rate",
    "NPS"
]

rfm_model_data = rfm[rfm_features + ["Churn_Risk"]].dropna()

X = rfm_model_data[rfm_features]
y = rfm_model_data["Churn_Risk"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

rf_model = RandomForestClassifier(
    random_state=42,
    n_estimators=200
)

rf_model.fit(X_train, y_train)

predictions = rf_model.predict(X_test)

print("\nRandom Forest Churn Model")
print(f"Accuracy: {accuracy_score(y_test, predictions):.3f}")

print("\nClassification Report:")
print(classification_report(y_test, predictions))

feature_importance = (
    pd.DataFrame({
        "Feature": rfm_features,
        "Importance": rf_model.feature_importances_
    })
    .sort_values("Importance", ascending=False)
)

print("\nChurn Feature Importance:")
print(feature_importance)


# =============================================================================
# 14. BUSINESS TAKEAWAYS
# =============================================================================
"""
Key analytical questions answered:

1. Which customer segments generate the most revenue?
2. Which products generate the most profit?
3. Which acquisition channels generate the most revenue per customer?
4. Is discount level associated with differences in profit?
5. Which sales variables are correlated with profit?
6. Which variables are useful for explaining profit in a regression model?
7. Which customer characteristics are useful for predicting churn risk?

The outputs from this Python analysis were used as analytical inputs and
validation for the SQL layer and Power BI dashboards.
"""
