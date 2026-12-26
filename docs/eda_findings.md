
# Exploratory Data Analysis Findings

## Project
E-Commerce Revenue Intelligence & Sales Performance Analytics

## Dataset
Olist Brazilian E-Commerce Public Dataset.

The analysis uses cleaned datasets stored in `data/processed/`.

## 1. Revenue Trends
- Total delivered item revenue: R$13,221,498.11.
- Delivered orders: 96,478.
- November 2017 was a particularly strong sales month, with item revenue of approximately R$987,765.
- Canceled and unavailable orders had associated item value of R$97,242.96. This is potential revenue at risk, not confirmed lost revenue.

## 2. Product Category Performance
- Health & Beauty generated the highest delivered item revenue: R$1,233,131.72.
- Watches & Gifts generated R$1,166,176.98.
- Bed, Bath & Table had the highest item count among the top 15 categories.
- Revenue does not represent profit because product acquisition costs are unavailable.

## 3. Customer Behaviour
- Actual unique customers: 96,096.
- Delivered customers: 93,358.
- Repeat customers: 2,801.
- Repeat customers generated approximately R$260.05 average historical item revenue per customer.
- One-time customers generated approximately R$137.96.
- `customer_unique_id` was used to identify repeat customers.

## 4. Regional Sales
- São Paulo generated R$5,065,820.02 in delivered item revenue.
- Rio de Janeiro generated R$1,758,005.01.
- Minas Gerais generated R$1,551,718.06.
- These three states contributed approximately 63.35% of delivered item revenue.

## 5. Delivery Performance
- Eligible delivered orders: 96,470.
- Average delivery time: 12.56 days.
- Late deliveries: 7,826.
- Late delivery rate: 8.11%.
- Average delay among late orders: 9.55 days.

## 6. Payment Analysis
- Total payment value: R$16,008,872.12.
- Credit card represented approximately 78.34% of payment value.
- Some orders had multiple payment records and payment methods.
- Payment value and delivered item revenue are different business measures.

## 7. Seller Performance
- São Paulo sellers generated R$8,509,511.46 in delivered item revenue.
- The highest-revenue individual seller generated R$226,987.93.
- Seller revenue represents item sales value, not seller profit.

## 8. Cancellation Analysis
- Total orders: 99,441.
- Canceled orders: 625.
- Unavailable orders: 609.
- Combined: 1,234 orders, approximately 1.24% of all orders.
- São Paulo had the highest absolute number of canceled and unavailable orders: 619.

## 9. Customer Satisfaction
- Late-delivery reviews had an average score of 2.57.
- On-time or early delivery reviews had an average score of 4.29.
- Approximately 46.16% of late-delivery reviews were one-star.
- Approximately 6.60% of on-time or early reviews were one-star.
- This is an association, not proof of causation.

## 10. Data Quality and Analysis Limitations
- Exact duplicate geolocation records were removed.
- Geolocation was aggregated to postal-code prefix using representative coordinates and city/state mappings.
- Ambiguous postal-code prefixes were flagged.
- Missing values were preserved where appropriate.
- All six tested foreign-key relationships had zero orphan records.
- Reviews were preserved because `review_id` is not unique.
- Fact tables have different levels of detail. Items, payments and reviews must be aggregated carefully before joining to avoid duplicate totals.
- Product costs are unavailable, so profit and profit margins cannot be calculated.
- Canceled/unavailable order values are potential revenue at risk, not confirmed losses.

## Conclusion
The exploratory analysis identified revenue concentration by product category and region, repeat-customer behaviour, seller performance, delivery delays, cancellation patterns and customer satisfaction differences.

These findings will guide the SQL analysis and Power BI dashboard development.
