# PLIX Business Analytics — Business Insights

**Python • SQL • Power BI • Business Decision-Making**

## 1. Business Objective

The objective was to understand what is driving revenue and profitability, where customer revenue is at risk, how acquisition and campaigns are performing, and where product and operational issues may be creating financial leakage.

### Business questions
- **Revenue & Growth:** Which segments, categories and products drive revenue?
- **Customer Retention:** Which customers show churn risk and how much revenue is exposed?
- **Marketing:** Which acquisition channels and campaigns create business value?
- **Product & Operations:** Where are returns, stock-out risk and delivery issues creating financial impact?

---

## 2. Data Used

- **Sales:** revenue, profit, discount, quantity, shipping, customer and product fields.
- **Customers:** customer segment and customer attributes.
- **Products:** product/category information.
- **Inventory:** stock status and inventory values.
- **Marketing:** acquisition channels and campaign information.
- **Returns:** refund amount and return shipping cost.
- **Customer RFM:** recency, frequency, monetary value, coupon usage, NPS and churn-risk fields.

---

# 3. Python Analysis

## 3.1 Data loading and preparation

Python was used to load the CSV datasets with pandas, inspect the data, standardize column names, merge related datasets and prepare analysis-ready tables.

### Workflow
1. Load Sales, Customers, Products, Inventory, Marketing, Returns and Customer RFM data.
2. Check dataset shape and columns.
3. Standardize column names.
4. Merge Sales + Customers using `CustomerID`.
5. Merge Sales + Returns using `OrderID` to create a return flag.

## 3.2 Exploratory analysis

Python analysis included:

- Revenue by customer segment.
- Top products by profit.
- Acquisition-channel revenue, profit, customers and revenue per customer.
- Average discount for returned vs non-returned orders.
- Correlation between profit, discount, shipping, quantity, rating, revenue and selling price.

## 3.3 Hypothesis testing — Discount vs Profit

### Business hypothesis

Higher discounting may be associated with lower profit.

**H₀:** There is no statistically significant difference in mean profit between low-discount and high-discount orders.

**H₁:** There is a statistically significant difference in mean profit between the two groups.

Groups:
- Low discount: `DiscountPct <= 10%`
- High discount: `DiscountPct > 10%`

Method:
- Welch independent two-sample t-test
- Significance level: `α = 0.05`

### Interview explanation

> “I used a t-test because I wanted to validate whether the observed difference in profit between low- and high-discount orders was statistically significant rather than relying only on a chart.”

The actual p-value from the analysis should be reported when presenting the project. The test establishes statistical evidence of a difference; it does **not** by itself prove that discounts caused the difference.

## 3.4 Predictive analysis

Two models were explored:

### Profit regression
Features:
- Selling Price
- Discount %
- Quantity
- Shipping Fee
- Customer Rating

Target:
- Profit

Purpose: identify which variables are associated with profit variation.

### Churn-risk classification
Features:
- Recency
- Frequency
- Monetary Value
- Coupon Usage Rate
- NPS

Target:
- Churn Risk

Model:
- Random Forest Classifier

Purpose: identify customer-level risk signals that can support retention prioritization.

---

# 4. SQL Analysis

SQL was used as the repeatable business-calculation layer.

Key analysis areas:

- Revenue and profit by category, product, state, city and acquisition channel.
- Profit margin.
- Average Order Value by acquisition channel.
- Revenue lost due to returns.
- Revenue at churn risk.
- Stock-out risk and stock status by category.
- Delivery SLA distribution.
- Customer RFM distribution.
- Campaign and acquisition-channel performance.

### Important business calculations

**Revenue Lost Due to Returns**

`Refund Amount + Return Shipping Cost`

**Profit Margin**

`Total Profit / Total Revenue`

**Average Order Value**

`Total Revenue / Number of Orders`

These metrics were then consumed by Power BI for business reporting.

---

# 5. Power BI Analysis

## 5.1 Executive Business Performance

Key dashboard KPIs:

- **Total Revenue:** ₹72.76M
- **Total Profit:** ₹19.95M
- **Profit Margin:** 27.42%
- **Revenue Growth:** 4.29%
- **Average Order Value:** ₹2.43K
- **Revenue Quality Index:** 20.43%

Key observations:
- Protein was a major revenue contributor.
- Revenue growth was positive but moderate.
- Profitability needs to be evaluated alongside revenue rather than treating revenue as the only success metric.
- State-level revenue showed meaningful geographic concentration.

## 5.2 Customer & Marketing Intelligence

Key dashboard KPIs:

- **Repeat Purchase Rate:** 78.41%
- **Average Predicted CLV:** $42.04K
- **Revenue at Risk:** ₹16.97M
- **High Churn Customers:** ~3K
- **Customer Acquisition Cost:** ₹2.32K
- **Campaign Efficiency:** 5.64

Key observations:
- A meaningful amount of revenue is associated with customers classified as high churn risk.
- Customer value should be considered when deciding whom to retain.
- Acquisition channels should be evaluated using customer value and profitability, not revenue alone.
- Campaign performance can be used to prioritize future marketing attention.

## 5.3 Product & Operations

Key dashboard KPIs:

- **Inventory Value:** ₹20.97M
- **Stock-out Risk Value:** ₹442.95K
- **Return Rate:** 5.00%
- **Delivery SLA:** 71.60%
- **Revenue Lost Due to Returns:** ~₹1.41M
- **Inventory Turnover Ratio:** 3.47

Key observations:
- Protein had the highest category-level revenue lost due to returns in the final analysis.
- Stock status by category identified categories containing critical stock.
- Inventory value was visualized by category using a treemap.
- Delivery performance showed room for improvement.

---

# 6. Key Business Insights

## 🟢 What's Working

- Protein is a major revenue contributor.
- Profit margin remains positive at **27.42%**.
- Repeat purchase rate of **78.41%** indicates a strong existing customer base in the analysed data.
- Inventory turnover of **3.47** indicates inventory is moving through the business.

## 🟡 Needs Attention

- **₹16.97M** of revenue is associated with customers classified as high churn risk.
- Approximately **₹1.41M** of revenue is lost through returns.
- **71.60% Delivery SLA** leaves room for fulfillment improvement.
- High-revenue products should also be evaluated on margin, discounts and return rates.

## 🔴 Immediate Actions

- Prioritize retention for high-value customers with elevated churn risk.
- Investigate high-return categories/products for quality, expectation and fulfillment issues.
- Review pricing and discounts for low-margin products.
- Prioritize replenishment for commercially important products with stock-out risk.
- Reassess acquisition and campaign allocation using customer value and profitability.

---

# 7. Business Recommendations

| Problem | Recommendation | Expected Impact |
|---|---|---|
| Churn risk | Target high-value/high-risk customers with personalized retention campaigns. | Protect revenue and improve repeat purchase. |
| Returns | Audit high-return categories/products and identify root causes. | Reduce revenue leakage and improve customer experience. |
| Low margins | Review discount depth, pricing and product economics. | Improve contribution margin. |
| Stock-out risk | Prioritize replenishment using commercial value and demand. | Reduce lost sales. |
| Delivery performance | Investigate delayed orders by partner, location and segment. | Improve SLA and customer experience. |
| Marketing efficiency | Allocate budget using customer value, profit and retention outcomes. | Improve quality of acquired customers. |

---

# 8. STAR Interview Story

### Situation
PLIX had multiple datasets covering sales, customers, marketing, returns and operations. The challenge was connecting the data to business decisions.

### Task
Build an analysis that explains revenue, profitability, customer risk, marketing efficiency and operational leakage.

### Action
Used Python for data cleaning, EDA, statistical testing and exploratory modelling; SQL for repeatable business metrics; and Power BI for decision-focused dashboards across executive performance, customer/marketing intelligence and product/operations.

### Result
The analysis highlighted revenue concentration, **₹16.97M revenue at churn risk**, approximately **₹1.41M revenue lost to returns**, stock-out exposure and delivery-SLA gaps. These findings translated into retention, pricing, replenishment and operational recommendations.

---

# 9. How to Position the Project

Do not present this as:

> “I built a Power BI dashboard.”

Present it as:

> **“I built a business analytics solution to identify where PLIX could protect revenue, improve profitability, retain valuable customers and reduce operational leakage.”**

The dashboard was the **delivery layer**. The actual work was the chain:

**Business Question → Data → Analysis → Insight → Decision**

---

# 10. Technical Stack

- **Python:** pandas, matplotlib, seaborn, scipy, scikit-learn
- **SQL:** business metrics, aggregations, segmentation and analysis
- **Excel:** data preparation and validation
- **Microsoft Fabric:** proposed modern data-platform architecture / analytical workflow
- **Power BI:** semantic reporting, KPIs, dashboards and interactive analysis

> **Credibility note:** If Microsoft Fabric was designed as the project architecture rather than actually used to ingest/process the data, describe it as a **designed/proposed Fabric architecture**, not as a historical production implementation.

---

# 11. Final Business Takeaway

The central lesson from the project was:

> **Revenue tells you what happened. Profitability, customer risk and operational metrics help explain whether that growth is healthy.**

The goal was therefore not to create more charts, but to connect numbers to decisions:

**High-value churn risk → Retention**

**High returns → Root-cause investigation**

**Low margins → Pricing/discount review**

**Stock-out risk → Replenishment**

**Weak acquisition efficiency → Marketing reallocation**

That is the mindset behind the PLIX Business Analytics project.
