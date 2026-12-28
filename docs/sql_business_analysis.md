# Phase 4: SQL Business Analysis

## Overview

This phase uses PostgreSQL and SQL to analyze the Brazilian E-Commerce Public Dataset by Olist. The objective is to answer business questions related to order performance, revenue, products, customers, payments, delivery, sellers, and customer satisfaction.

**Database:** `ecommerce_analytics`  
**Database version:** PostgreSQL 18.6  
**SQL script:** `sql/02_business_analysis.sql`

## SQL Concepts Implemented

| SQL Concept | Application |
|---|---|
| SELECT, WHERE | Retrieve and filter business records |
| ORDER BY, LIMIT | Sort results and identify top performers |
| COUNT, SUM, AVG | Calculate business metrics |
| GROUP BY, HAVING | Summarize and filter grouped results |
| INNER JOIN, LEFT JOIN | Combine related datasets |
| CASE WHEN | Classify customers and delivery outcomes |
| Aggregate FILTER | Calculate conditional order counts |
| Subqueries | Compare customer revenue against average revenue |
| CTEs | Organize multi-step analytical queries |
| RANK and DENSE_RANK | Rank categories and sellers |
| LAG | Compare revenue with the previous observed month |
| SUM OVER | Calculate cumulative revenue |

## Business Analyses

1. **Order Status Distribution:** Measures the number of orders in each status.
2. **Monthly Revenue:** Evaluates monthly delivered item revenue and freight revenue.
3. **Product Category Performance:** Identifies categories generating the highest item revenue.
4. **Regional Sales:** Compares delivered orders and item revenue across customer states.
5. **Repeat Customer Analysis:** Segments customers based on their number of delivered orders.
6. **Delivery Performance:** Calculates late deliveries and the late-delivery percentage.
7. **Payment Method Analysis:** Compares payment records, unique orders, and payment values.
8. **Seller Performance:** Identifies sellers with the highest delivered item revenue.
9. **Potential Revenue at Risk:** Measures item value associated with cancelled and unavailable orders.
10. **Customer Satisfaction:** Compares review scores for late and on-time or early deliveries.
11. **Category Ranking:** Uses `RANK()` to rank categories by item revenue.
12. **Month-over-Month Revenue:** Uses `LAG()` to compare revenue with the previous observed month.
13. **Cumulative Revenue:** Uses a windowed `SUM()` to calculate running revenue.
14. **Seller Ranking by State:** Uses `DENSE_RANK()` with `PARTITION BY`.
15. **Above-Average Customer Revenue:** Uses a subquery to identify customers whose delivered item revenue exceeds the average.

## Important Business Rules and Limitations

- Item revenue is calculated using `order_items.price`; freight is reported separately.
- The dataset does not contain product acquisition costs, so actual profit cannot be calculated.
- Cancelled and unavailable order values represent potential revenue at risk, not confirmed revenue leakage.
- `customer_unique_id` identifies actual customers across multiple orders. `customer_id` is specific to an order's customer record.
- Payment methods can overlap across orders. Unique order counts by payment method should not be added together.
- Order items and payments have different data grains. Aggregate them separately before combining their totals to prevent many-to-many join multiplication.
- Multiple review records can exist for an order; review analysis preserves review records.
- Delivery and review-score comparisons show association, not causation.
- Monthly revenue comparisons use the previous month present in the aggregated results. If a month has no delivered orders, it will not appear as a row unless a calendar table is introduced.
- Regional analysis uses customer state from the customer table, not address-level geolocation.

## Project Outcome

This phase applies SQL to transform relational data into business metrics and analytical outputs. It provides the SQL foundation for the Power BI dashboards planned in the next phase.

