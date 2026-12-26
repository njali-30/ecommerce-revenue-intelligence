# E-Commerce Revenue Intelligence & Sales Performance Analytics

## Project Overview

An end-to-end e-commerce data analytics project focused on analyzing transaction data, evaluating sales performance, and generating actionable business insights.

The project uses the Brazilian E-Commerce Public Dataset by Olist to explore revenue trends, product performance, customer purchasing behaviour, regional sales, delivery performance, payment methods, seller performance, and customer satisfaction.

The project is being developed using Python, PostgreSQL, SQL, Power BI, and DAX.

## Business Objectives

- Analyze revenue and sales performance across different order statuses and time periods.
- Identify top-performing product categories.
- Understand customer purchasing behaviour and repeat purchases.
- Evaluate sales distribution across Brazilian states.
- Measure delivery performance and identify late-delivery trends.
- Analyze payment methods and transaction patterns.
- Evaluate seller performance.
- Identify cancelled and unavailable orders and estimate potential revenue at risk.
- Understand the relationship between delivery performance and customer satisfaction.
- Develop interactive business intelligence dashboards.

## Technology Stack

**Data Analysis and Processing**
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

**Database and Querying**
- PostgreSQL
- SQL

**Business Intelligence**
- Power BI
- DAX

**Development and Version Control**
- Git
- GitHub
- VS Code

## Dataset

**Brazilian E-Commerce Public Dataset by Olist**

Source: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

The dataset contains approximately 100,000 orders from a Brazilian e-commerce marketplace, covering the period from September 2016 to October 2018.

It includes information about:
- Customers
- Orders
- Order items
- Payments
- Reviews
- Products
- Sellers
- Geolocation
- Product category translations

## Project Architecture

Raw Data → Python Data Inspection & Cleaning → Exploratory Data Analysis → PostgreSQL → SQL Analytics → Power BI Dashboard → Business Insights

## Project Progress

### Phase 1: Project Setup and Data Acquisition — Completed

- Created the project repository and directory structure.
- Acquired and organized the Olist dataset.
- Configured the Python development environment.
- Initialized Git and GitHub version control.

### Phase 2: Python Data Cleaning and Exploratory Data Analysis — Completed

**Data Preparation**
- Inspected all nine source CSV files.
- Analyzed missing values, duplicate records, and data inconsistencies.
- Converted date columns into appropriate datetime formats.
- Cleaned and standardized product category information.
- Created a representative geolocation lookup by postal-code prefix.
- Preserved records with missing values where appropriate instead of making unsupported assumptions.

**Data Validation**
- Validated primary-key and foreign-key relationships.
- Checked relationships between orders, customers, products, sellers, payments, order items, and reviews.
- Verified cleaned datasets against expected missing-value counts.
- Identified different data grains to avoid incorrect aggregations and many-to-many join multiplication.

**Exploratory Data Analysis**

Completed analysis in the following areas:

1. Revenue trends and order-status analysis.
2. Product category performance.
3. Customer purchasing behaviour and repeat purchases.
4. Regional sales performance.
5. Overall delivery performance.
6. Delivery performance by customer state.
7. Payment method analysis.
8. Seller performance.
9. Cancellation and potential revenue-at-risk analysis.
10. Customer satisfaction and delivery performance.

**Selected Findings**

- Delivered orders generated approximately R$13.22 million in item revenue.
- Health and Beauty was the highest-revenue product category, generating approximately R$1.23 million in delivered item revenue.
- São Paulo contributed approximately 38.3% of delivered item revenue by customer state.
- Approximately 8.11% of delivered orders with valid delivery dates were delivered late.
- Repeat customers represented approximately 3% of delivered customers in the analyzed dataset.
- Cancelled and unavailable orders represented approximately 1.24% of all orders, with associated item value of approximately R$97,243.
- Late-delivered orders had a substantially lower average review score than on-time or early-delivered orders.

Detailed findings and analysis limitations are documented in `docs/eda_findings.md`.

## Project Structure

```text
ecommerce-revenue-intelligence/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── docs/
│   └── eda_findings.md
│
├── notebooks/
│
├── reports/
│   ├── figures/
│   └── analytical CSV reports
│
├── src/
│   ├── data inspection scripts
│   ├── data cleaning scripts
│   ├── validation scripts
│   └── exploratory data analysis scripts
│
├── sql/
│
├── powerbi/
│
├── .gitignore
└── README.md
```

## Important Analytical Considerations

- The dataset does not contain product acquisition costs; therefore, this project focuses on revenue and sales performance rather than claiming actual profit.
- Cancelled and unavailable order values are treated as potential revenue at risk, not confirmed revenue leakage.
- `customer_unique_id` is used to identify repeat customers rather than the order-specific `customer_id`.
- Payment records and order items have different levels of detail. They must be aggregated carefully before joining to avoid inflated totals.
- Geolocation analysis uses representative postal-code-prefix mappings, not verified delivery addresses.
- Associations between delivery delays and review scores do not establish causation.

## Upcoming Phases

- **Phase 3:** PostgreSQL database design and data loading.
- **Phase 4:** SQL-based business analysis.
- **Phase 5:** Power BI dashboard development using DAX.
- **Phase 6:** Final business insights, documentation, and project presentation.

## Project Status

<ins>Python data cleaning and exploratory data analysis completed.</ins>

PostgreSQL integration, SQL analytics, and Power BI dashboard development are planned next.
