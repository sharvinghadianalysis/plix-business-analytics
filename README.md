# PLIX Business Analytics | From Data to Business Decisions

> **I didn't build a dashboard. I tried to solve a business problem.**

An end-to-end business analytics project built around **PLIX**, a wellness & nutrition brand, to understand what is driving revenue, profitability, customer retention, marketing efficiency and operational performance.

The objective was simple:

**Turn business data → identify problems → quantify their financial impact → recommend actions.**

---

## 🎯 The Business Problem

If I were managing the business, I would want answers to five questions:

### 💰 Revenue & Profitability
- Which categories and products drive revenue?
- Is high revenue translating into healthy profitability?
- Where are discounts affecting margins?

### 👥 Customer Retention
- Which customers are at risk of churn?
- How much revenue is potentially at risk?
- Are high-value customers also the customers we need to retain?

### 📢 Marketing
- Which acquisition channels bring valuable customers?
- Which campaigns deserve more attention?
- Is revenue growth coming at an acceptable acquisition cost?

### 📦 Product & Operations
- Which categories create the highest return-related revenue loss?
- Where is stock-out risk concentrated?
- How is delivery performance affecting the customer experience?

### 📈 Management Question

> **Where should the business act first?**

---

# 🔎 What I Found

### 🟢 Revenue is strong, but revenue alone doesn't tell the story

- Total Revenue: **₹72.76M**
- Total Profit: **₹19.95M**
- Profit Margin: **27.42%**
- Revenue Growth: **4.29%**
- Protein emerged as a major revenue contributor.

### 🟡 Customer retention represents a significant opportunity

- Repeat Purchase Rate: **78.41%**
- ~**3K high-churn-risk customers**
- **₹16.97M revenue associated with high churn risk**

The important business question became:

> **How much revenue could be protected through targeted retention?**

### 🔴 Operational leakage directly affects financial performance

- Revenue Lost Due to Returns: **~₹1.41M**
- Return Rate: **5.00%**
- Delivery SLA: **71.60%**
- Stock-out Risk Value: **₹442.95K**

Returns, stock availability and delivery are therefore not just operational metrics — they have financial consequences.

---

# 🧠 From Insights → Decisions

| Finding | Business Action |
|---|---|
| High-value customers at churn risk | Prioritize retention campaigns |
| High-return categories | Investigate product quality & fulfillment |
| Low-margin products | Review pricing and discount strategy |
| Stock-out exposure | Prioritize replenishment |
| Weak acquisition efficiency | Reassess marketing allocation |
| Delivery SLA gaps | Investigate delayed orders and fulfillment |

---

# 🛠️ Analytics Workflow

```text
Raw Business Data
       ↓
Data Cleaning & Validation
       ↓
Python EDA & Statistical Analysis
       ↓
SQL Business Metrics
       ↓
Analytical Data Model
       ↓
Power BI Dashboards
       ↓
Business Insights
       ↓
Recommended Actions
🔬 Analytical Work
Python

Used Python for:

Data loading and cleaning
Exploratory Data Analysis
Revenue and profit analysis
Customer segmentation analysis
Correlation analysis
Discount vs. profit analysis
Hypothesis testing using Welch's t-test
Profit regression
Customer churn-risk classification
Example hypothesis

H₀: High and low discount orders have no significant difference in mean profit.

H₁: High and low discount orders have a significant difference in mean profit.

A Welch independent two-sample t-test was used with α = 0.05.

SQL

SQL was used to create repeatable business metrics including:

Revenue
Profit
Profit Margin
Average Order Value
Revenue by Category
Revenue by State
Revenue by Acquisition Channel
Revenue Lost Due to Returns
Customer Churn Risk
Stock Status
Delivery SLA
Campaign Performance

SQL acted as the business calculation layer before visualization.

Power BI

Three decision-focused dashboards were developed:

1. Business Performance

Revenue, profit, margin, growth, AOV, category and geographic performance.

2. Customer & Marketing Intelligence

Customer segments, RFM distribution, churn risk, CLV, acquisition channels and campaign performance.

3. Product & Operations

Inventory value, stock-out risk, returns, delivery SLA, product performance and operational leakage.

The objective was not to maximize the number of visuals.

It was to answer:

What happened → Why → Where → What should we do?

📊 Key KPIs
KPI	Value
Total Revenue	₹72.76M
Total Profit	₹19.95M
Profit Margin	27.42%
Revenue Growth	4.29%
Average Order Value	₹2.43K
Repeat Purchase Rate	78.41%
Revenue at Churn Risk	₹16.97M
Revenue Lost to Returns	~₹1.41M
Inventory Value	₹20.97M
Stock-out Risk Value	₹442.95K
Delivery SLA	71.60%
🗂️ Project Structure
plix-business-analytics/
│
├── PLIX_Python_Analysis.py
├── PLIX_Python_Analysis.docx
├── PLIX_SQL_Analysis.docx
├── Plix_powerBI2.pbix
├── PLIX_Business_Insights.md
├── PLIX_DATASET.zip
└── README.md
⚙️ Tech Stack

Python

Pandas
Matplotlib
Seaborn
SciPy
Scikit-learn

SQL

MySQL

BI

Power BI
DAX

Data / Architecture

Microsoft Fabric architecture

Supporting Tools

Excel

Microsoft Fabric is presented as the proposed modern data-platform architecture for this project. It should not be interpreted as a production Fabric implementation unless explicitly stated.

💼 What This Project Demonstrates

This project goes beyond dashboard creation.

It demonstrates my ability to:

Translate business questions into analytical problems
Work across multiple business datasets
Build reusable business metrics
Validate assumptions statistically
Connect customer, financial, marketing and operational data
Translate analysis into business recommendations
Present insights for decision-making
⭐ The Main Takeaway

Revenue tells you what happened.

Profitability, customer risk and operational metrics tell you whether that growth is healthy.

The goal of this project was therefore not to create more charts.

It was to connect:

Business Question → Data → Analysis → Insight → Decision

Built as part of my transition from e-commerce operations into data analytics.

Python | SQL | Power BI | Excel | Business Analytics | E-commerce
