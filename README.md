# E-Commerce Revenue Intelligence & Sales Performance Analytics

## Project Overview

An end-to-end e-commerce data analytics project focused on analyzing transaction data, evaluating sales performance, and generating actionable business insights.

The project uses the Brazilian E-Commerce Public Dataset by Olist to explore revenue trends, product performance, customer purchasing behaviour, regional sales, delivery performance, payment methods, seller performance, and customer satisfaction.

The project uses Python, PostgreSQL, SQL, Power BI, and DAX.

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
- PostgreSQL 18
- SQL
- SQLAlchemy
- psycopg2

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

Raw Data → Python Data Inspection & Cleaning → Exploratory Data Analysis → PostgreSQL Database → SQL Business Analysis → Power BI Dashboard → Business Insights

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

### Phase 3: PostgreSQL Database Integration — Completed

**Database Setup**
- Installed and configured PostgreSQL 18.6.
- Created the `ecommerce_analytics` database.
- Established a Python-to-PostgreSQL connection using SQLAlchemy and psycopg2.

**Database Design**
- Designed and created eight relational tables:
  - customers
  - orders
  - order_items
  - payments
  - reviews
  - products
  - sellers
  - geolocation_by_zip
- Implemented primary keys, foreign keys, and composite keys.
- Created indexes on frequently joined columns.
- Used surrogate primary keys for payment and review records.

**Data Loading**
- Developed a Python script to load cleaned CSV files into PostgreSQL.
- Converted date columns into appropriate timestamp values.
- Preserved nullable product attributes.
- Loaded records in batches using Pandas and SQLAlchemy.

**Database Validation**

All eight tables matched their expected source record counts.

| Table | Imported Records |
|---|---:|
| Customers | 99,441 |
| Orders | 99,441 |
| Order Items | 112,650 |
| Payments | 103,886 |
| Reviews | 99,224 |
| Products | 32,951 |
| Sellers | 3,095 |
| Geolocation | 19,015 |
| **Total** | **576,761** |

Additional validation:
- All eight tables passed primary-key uniqueness checks.
- All six foreign-key relationships returned zero orphan records.
- All 99,441 orders had valid purchase timestamps.
- 96,476 orders had recorded customer delivery timestamps.

Detailed implementation is documented in `docs/postgresql_implementation.md`.

### Phase 4: SQL Business Analysis

**SQL Implementation**

Developed a PostgreSQL SQL script to perform business-oriented analysis using the relational database.

**Business Analysis Areas**

1. Order status distribution.
2. Monthly delivered revenue and freight analysis.
3. Product category revenue performance.
4. Regional sales performance by customer state.
5. Repeat customer analysis.
6. Delivery performance and late-delivery percentage.
7. Payment method analysis.
8. Seller revenue performance.
9. Potential revenue at risk from cancelled and unavailable orders.
10. Customer satisfaction compared with delivery performance.

**Advanced SQL Concepts**

- Data retrieval and filtering using `SELECT`, `WHERE`, and `ORDER BY`.
- Aggregate functions including `COUNT()`, `SUM()`, and `AVG()`.
- Grouping and filtering aggregated results using `GROUP BY` and `HAVING`.
- Combining relational tables using `INNER JOIN` and `LEFT JOIN`.
- Conditional logic using `CASE WHEN`.
- Conditional aggregation using `FILTER`.
- Common Table Expressions (CTEs) for organizing multi-step queries.
- Subqueries for customer revenue comparisons.
- Window functions including `RANK()`, `DENSE_RANK()`, `LAG()`, and cumulative `SUM()`.
- Revenue ranking and month-over-month revenue comparisons.

**SQL Implementation Files**

- `sql/02_business_analysis.sql`
- `docs/sql_business_analysis.md`

The analysis accounts for different data grains, overlapping payment methods, and dataset limitations to avoid misleading business metrics.

### Phase 5: Power BI Dashboard Development — Upcoming

- Connect Power BI to the PostgreSQL database.
- Develop data models and relationships.
- Create calculated measures using DAX.
- Build interactive dashboards for revenue, products, customers, delivery, payments, and seller performance.
- Develop visualizations and business insights using the analyzed data.

### Phase 6: Final Business Insights and Project Presentation — Upcoming

- Consolidate findings from Python, SQL, and Power BI.
- Document key business insights and recommendations.
- Finalize project documentation.
- Prepare the project for portfolio presentation.

## Project Structure

```text
ecommerce-revenue-intelligence/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── docs/
│   ├── eda_findings.md
│   ├── postgresql_implementation.md
│   └── sql_business_analysis.md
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
│   ├── exploratory data analysis scripts
│   └── load_data_to_postgres.py
│
├── sql/
│   ├── 01_create_tables.sql
│   └── 02_business_analysis.sql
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
- Payment method order counts can overlap because an order may have multiple payment records.
- Multiple review records can exist for an order, so review analysis preserves individual review records.
- Month-over-month comparisons use the previous available month in the aggregated results; months without delivered orders require calendar-based handling for a continuous monthly series.
- Associations between delivery delays and review scores do not establish causation.

## Project Status

**Completed:**
- Project setup and data acquisition.
- Python data cleaning and exploratory data analysis.
- PostgreSQL database design, data loading, and validation.
- SQL business analysis implementation.

**In Progress:** Power BI dashboard development.

**Upcoming:** Final business insights, documentation, and project presentation.