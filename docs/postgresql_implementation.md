# PostgreSQL Database Implementation

## Overview

Integrated the cleaned Olist Brazilian E-Commerce dataset into PostgreSQL to support structured data storage and SQL-based business analysis.

**Database:** `ecommerce_analytics`

**PostgreSQL Version:** 18.6

**Integration:** Python, Pandas, SQLAlchemy, psycopg2

## Database Schema

Created eight relational tables:

| Table | Records | Primary Key |
|---|---:|---|
| customers | 99,441 | customer_id |
| orders | 99,441 | order_id |
| order_items | 112,650 | order_id + order_item_id |
| payments | 103,886 | payment_record_id |
| reviews | 99,224 | review_record_id |
| products | 32,951 | product_id |
| sellers | 3,095 | seller_id |
| geolocation_by_zip | 19,015 | zip_code_prefix |

## Database Relationships

- Orders → Customers
- Order Items → Orders
- Order Items → Products
- Order Items → Sellers
- Payments → Orders
- Reviews → Orders

Foreign-key constraints were created to maintain referential integrity.

## Data Loading

Developed a Python script using Pandas and SQLAlchemy to:

- Read cleaned CSV datasets.
- Convert date columns to datetime values.
- Handle nullable product attributes.
- Load records into existing PostgreSQL tables.
- Insert data in batches.
- Validate imported row counts.

## Data Validation Results

**Row Count Validation:** All eight tables matched their expected source record counts.

**Primary-Key Validation:** All eight tables passed uniqueness checks.

**Foreign-Key Validation:** All six relationships returned zero orphan records.

**Timestamp Validation:**
- Total orders: 99,441
- Valid purchase timestamps: 99,441
- Recorded customer delivery timestamps: 96,476

## Important Database Design Decisions

- Used a composite primary key for order items.
- Generated surrogate primary keys for payments and reviews.
- Preserved multiple payment and review records.
- Used appropriate numeric, timestamp, text, and boolean data types.
- Added indexes to frequently joined columns.
- Maintained separate tables for different data grains to prevent incorrect aggregations.

## Phase Status

PostgreSQL database creation, schema implementation, CSV loading, and initial integrity validation completed.

Next: SQL-based business analysis using joins, aggregations, CTEs, subqueries, and window functions.