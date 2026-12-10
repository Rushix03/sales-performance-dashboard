-- SQL examples for PostgreSQL. Adjust data types/table names for your database.
-- Import data/sales_data_50000.csv into a table named sales.

-- 1. Overall KPIs
SELECT
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(quantity) AS units_sold,
    ROUND(SUM(revenue)::numeric, 2) AS total_revenue,
    ROUND(SUM(profit)::numeric, 2) AS total_profit,
    ROUND(100.0 * SUM(profit) / NULLIF(SUM(revenue), 0), 2) AS profit_margin_pct
FROM sales;

-- 2. Monthly trend
SELECT
    DATE_TRUNC('month', order_date)::date AS month,
    SUM(revenue) AS revenue,
    SUM(profit) AS profit
FROM sales
GROUP BY 1
ORDER BY 1;

-- 3. Category performance
SELECT
    category,
    COUNT(DISTINCT order_id) AS orders,
    SUM(quantity) AS units_sold,
    SUM(revenue) AS revenue,
    SUM(profit) AS profit,
    ROUND(100.0 * SUM(profit) / NULLIF(SUM(revenue), 0), 2) AS profit_margin_pct
FROM sales
GROUP BY category
ORDER BY profit ASC;

-- 4. Regional performance
SELECT
    region,
    SUM(revenue) AS revenue,
    SUM(profit) AS profit,
    ROUND(100.0 * SUM(profit) / NULLIF(SUM(revenue), 0), 2) AS profit_margin_pct
FROM sales
GROUP BY region
ORDER BY revenue DESC;

-- 5. Rank categories by profit within each region (window function)
WITH regional_category AS (
    SELECT region, category, SUM(profit) AS profit
    FROM sales
    GROUP BY region, category
)
SELECT
    region,
    category,
    profit,
    DENSE_RANK() OVER (PARTITION BY region ORDER BY profit DESC) AS profit_rank
FROM regional_category
ORDER BY region, profit_rank;

-- 6. Discount review
SELECT
    discount_pct,
    COUNT(*) AS order_lines,
    AVG(profit) AS average_profit,
    SUM(revenue) AS revenue
FROM sales
GROUP BY discount_pct
ORDER BY discount_pct;
