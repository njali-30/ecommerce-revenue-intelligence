
-- ============================================================
-- E-COMMERCE REVENUE INTELLIGENCE & SALES PERFORMANCE ANALYTICS
-- Phase 4: SQL Business Analysis
-- Database: ecommerce_analytics
-- ============================================================


-- 1. ORDER STATUS DISTRIBUTION
-- Business question: How are orders distributed by status?

SELECT
    order_status,
    COUNT(*) AS total_orders
FROM orders
GROUP BY order_status
ORDER BY total_orders DESC;


-- 2. MONTHLY DELIVERED REVENUE
-- Business question: How does delivered item revenue change monthly?
-- Revenue definition: Sum of item prices, excluding freight.

SELECT
    DATE_TRUNC('month', o.order_purchase_timestamp)::date AS order_month,
    COUNT(DISTINCT o.order_id) AS total_orders,
    SUM(oi.price) AS item_revenue,
    SUM(oi.freight_value) AS freight_revenue
FROM orders o
JOIN order_items oi
    ON o.order_id = oi.order_id
WHERE o.order_status = 'delivered'
GROUP BY DATE_TRUNC('month', o.order_purchase_timestamp)
ORDER BY order_month;


-- 3. TOP PRODUCT CATEGORIES
-- Business question: Which product categories generate the most revenue?

SELECT
    p.category_name_english AS product_category,
    COUNT(*) AS total_items_sold,
    SUM(oi.price) AS item_revenue,
    ROUND(AVG(oi.price)::numeric, 2) AS average_item_price
FROM order_items oi
JOIN orders o
    ON oi.order_id = o.order_id
JOIN products p
    ON oi.product_id = p.product_id
WHERE o.order_status = 'delivered'
GROUP BY p.category_name_english
ORDER BY item_revenue DESC
LIMIT 10;


-- 4. REGIONAL SALES PERFORMANCE
-- Business question: Which customer states generate the most revenue?

SELECT
    c.customer_state,
    COUNT(DISTINCT o.order_id) AS total_orders,
    SUM(oi.price) AS item_revenue
FROM orders o
JOIN customers c
    ON o.customer_id = c.customer_id
JOIN order_items oi
    ON o.order_id = oi.order_id
WHERE o.order_status = 'delivered'
GROUP BY c.customer_state
ORDER BY item_revenue DESC;


-- 5. REPEAT CUSTOMER ANALYSIS
-- Business question: How many customers placed multiple delivered orders?

WITH customer_orders AS (
    SELECT
        c.customer_unique_id,
        COUNT(DISTINCT o.order_id) AS total_orders
    FROM customers c
    JOIN orders o
        ON c.customer_id = o.customer_id
    WHERE o.order_status = 'delivered'
    GROUP BY c.customer_unique_id
)
SELECT
    CASE
        WHEN total_orders = 1 THEN 'One-time Customer'
        ELSE 'Repeat Customer'
    END AS customer_type,
    COUNT(*) AS total_customers,
    SUM(total_orders) AS total_orders
FROM customer_orders
GROUP BY customer_type
ORDER BY total_customers DESC;


-- 6. DELIVERY PERFORMANCE
-- Business question: How many delivered orders were late?

SELECT
    COUNT(*) AS total_delivered_orders,
    COUNT(*) FILTER (
        WHERE order_delivered_customer_date >
              order_estimated_delivery_date
    ) AS late_orders,
    COUNT(*) FILTER (
        WHERE order_delivered_customer_date <=
              order_estimated_delivery_date
    ) AS on_time_or_early_orders,
    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE order_delivered_customer_date >
                  order_estimated_delivery_date
        ) / NULLIF(COUNT(*), 0),
        2
    ) AS late_delivery_percentage
FROM orders
WHERE order_status = 'delivered'
  AND order_delivered_customer_date IS NOT NULL
  AND order_estimated_delivery_date IS NOT NULL;


-- 7. PAYMENT METHOD ANALYSIS
-- Business question: Which payment methods contribute the most payment value?
-- Note: Orders can have multiple payment methods.

SELECT
    payment_type,
    COUNT(*) AS payment_records,
    COUNT(DISTINCT order_id) AS unique_orders,
    SUM(payment_value) AS total_payment_value,
    ROUND(AVG(payment_value)::numeric, 2) AS average_payment_value
FROM payments
GROUP BY payment_type
ORDER BY total_payment_value DESC;


-- 8. SELLER PERFORMANCE
-- Business question: Which sellers generate the highest delivered item revenue?

SELECT
    s.seller_id,
    s.seller_state,
    COUNT(DISTINCT o.order_id) AS total_orders,
    COUNT(*) AS total_items_sold,
    SUM(oi.price) AS item_revenue
FROM sellers s
JOIN order_items oi
    ON s.seller_id = oi.seller_id
JOIN orders o
    ON oi.order_id = o.order_id
WHERE o.order_status = 'delivered'
GROUP BY s.seller_id, s.seller_state
ORDER BY item_revenue DESC
LIMIT 10;


-- 9. POTENTIAL REVENUE AT RISK
-- Business question: What item value is associated with cancelled
-- and unavailable orders?
-- This is potential revenue at risk, not confirmed revenue leakage.

WITH order_item_totals AS (
    SELECT
        order_id,
        SUM(price) AS item_value
    FROM order_items
    GROUP BY order_id
)
SELECT
    o.order_status,
    COUNT(*) AS total_orders,
    COALESCE(SUM(oit.item_value), 0) AS associated_item_value
FROM orders o
LEFT JOIN order_item_totals oit
    ON o.order_id = oit.order_id
WHERE o.order_status IN ('canceled', 'unavailable')
GROUP BY o.order_status
ORDER BY associated_item_value DESC;


-- 10. CUSTOMER SATISFACTION AND DELIVERY
-- Business question: How do review scores differ for late and
-- on-time/early deliveries?
-- This is an association, not proof of causation.

SELECT
    CASE
        WHEN o.order_delivered_customer_date >
             o.order_estimated_delivery_date
            THEN 'Late'
        ELSE 'On Time or Early'
    END AS delivery_category,
    COUNT(*) AS review_records,
    ROUND(AVG(r.review_score)::numeric, 2) AS average_review_score
FROM reviews r
JOIN orders o
    ON r.order_id = o.order_id
WHERE o.order_status = 'delivered'
  AND o.order_delivered_customer_date IS NOT NULL
  AND o.order_estimated_delivery_date IS NOT NULL
GROUP BY delivery_category
ORDER BY average_review_score DESC;


-- 11. CATEGORY RANKING USING WINDOW FUNCTIONS
-- Business question: What is the revenue ranking of product categories?

WITH category_revenue AS (
    SELECT
        p.category_name_english AS product_category,
        SUM(oi.price) AS item_revenue
    FROM order_items oi
    JOIN orders o
        ON oi.order_id = o.order_id
    JOIN products p
        ON oi.product_id = p.product_id
    WHERE o.order_status = 'delivered'
    GROUP BY p.category_name_english
)
SELECT
    product_category,
    item_revenue,
    RANK() OVER (ORDER BY item_revenue DESC) AS revenue_rank
FROM category_revenue
ORDER BY revenue_rank;


-- 12. MONTH-OVER-MONTH REVENUE GROWTH
-- Business question: How does monthly revenue compare with the
-- previous month?

WITH monthly_revenue AS (
    SELECT
        DATE_TRUNC('month', o.order_purchase_timestamp)::date
            AS order_month,
        SUM(oi.price) AS item_revenue
    FROM orders o
    JOIN order_items oi
        ON o.order_id = oi.order_id
    WHERE o.order_status = 'delivered'
    GROUP BY DATE_TRUNC('month', o.order_purchase_timestamp)
),
revenue_comparison AS (
    SELECT
        order_month,
        item_revenue,
        LAG(item_revenue) OVER (
            ORDER BY order_month
        ) AS previous_month_revenue
    FROM monthly_revenue
)
SELECT
    order_month,
    item_revenue,
    previous_month_revenue,
    ROUND(
        100.0 * (item_revenue - previous_month_revenue)
        / NULLIF(previous_month_revenue, 0),
        2
    ) AS revenue_growth_percentage
FROM revenue_comparison
ORDER BY order_month;


-- 13. RUNNING MONTHLY REVENUE
-- Business question: What is the cumulative delivered item revenue?

WITH monthly_revenue AS (
    SELECT
        DATE_TRUNC('month', o.order_purchase_timestamp)::date
            AS order_month,
        SUM(oi.price) AS item_revenue
    FROM orders o
    JOIN order_items oi
        ON o.order_id = oi.order_id
    WHERE o.order_status = 'delivered'
    GROUP BY DATE_TRUNC('month', o.order_purchase_timestamp)
)
SELECT
    order_month,
    item_revenue,
    SUM(item_revenue) OVER (
        ORDER BY order_month
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS cumulative_revenue
FROM monthly_revenue
ORDER BY order_month;


-- 14. SELLER REVENUE RANKING WITH DENSE_RANK
-- Business question: How do sellers rank within each state?

WITH seller_revenue AS (
    SELECT
        s.seller_id,
        s.seller_state,
        SUM(oi.price) AS item_revenue
    FROM sellers s
    JOIN order_items oi
        ON s.seller_id = oi.seller_id
    JOIN orders o
        ON oi.order_id = o.order_id
    WHERE o.order_status = 'delivered'
    GROUP BY s.seller_id, s.seller_state
)
SELECT
    seller_id,
    seller_state,
    item_revenue,
    DENSE_RANK() OVER (
        PARTITION BY seller_state
        ORDER BY item_revenue DESC
    ) AS seller_state_rank
FROM seller_revenue
ORDER BY seller_state, seller_state_rank;


-- 15. CUSTOMERS SPENDING ABOVE THE AVERAGE
-- Business question: Which customers have higher delivered item
-- revenue than the average customer?

WITH customer_revenue AS (
    SELECT
        c.customer_unique_id,
        SUM(oi.price) AS total_item_revenue
    FROM customers c
    JOIN orders o
        ON c.customer_id = o.customer_id
    JOIN order_items oi
        ON o.order_id = oi.order_id
    WHERE o.order_status = 'delivered'
    GROUP BY c.customer_unique_id
)
SELECT
    customer_unique_id,
    total_item_revenue
FROM customer_revenue
WHERE total_item_revenue > (
    SELECT AVG(total_item_revenue)
    FROM customer_revenue
)
ORDER BY total_item_revenue DESC;
