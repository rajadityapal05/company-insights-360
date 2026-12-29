
-- Company Insights 360
-- Business Analysis Queries

-- 1. Department performance
SELECT
    d.department_name,
    COUNT(DISTINCT e.employee_id) AS total_employees,
    ROUND(AVG(e.salary), 2) AS average_salary,
    ROUND(AVG(e.performance_score), 2) AS average_performance
FROM departments d
LEFT JOIN employees e
    ON d.department_id = e.department_id
GROUP BY d.department_id, d.department_name
ORDER BY average_performance DESC;


-- 2. Regional sales and profitability
SELECT
    region,
    ROUND(SUM(revenue), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(
        SUM(profit) * 100.0 / NULLIF(SUM(revenue), 0), 2
    ) AS profit_margin_percent
FROM sales
GROUP BY region
ORDER BY total_sales DESC;


-- 3. Top 10 employees by sales
SELECT
    e.employee_id,
    e.employee_name,
    d.department_name,
    ROUND(SUM(s.revenue), 2) AS total_sales,
    ROUND(SUM(s.profit), 2) AS total_profit
FROM employees e
JOIN departments d
    ON e.department_id = d.department_id
JOIN sales s
    ON e.employee_id = s.employee_id
GROUP BY e.employee_id, e.employee_name, d.department_name
ORDER BY total_sales DESC
LIMIT 10;


-- 4. Department profit contribution
SELECT
    d.department_name,
    ROUND(SUM(s.revenue), 2) AS total_revenue,
    ROUND(SUM(s.profit), 2) AS total_profit,
    ROUND(
        SUM(s.profit) * 100.0 /
        NULLIF((SELECT SUM(profit) FROM sales), 0), 2
    ) AS profit_contribution_percent
FROM departments d
JOIN sales s
    ON d.department_id = s.department_id
GROUP BY d.department_id, d.department_name
ORDER BY total_profit DESC;


-- 5. Yearly sales performance
SELECT
    SUBSTR(sale_date, 1, 4) AS sales_year,
    ROUND(SUM(revenue), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales
GROUP BY SUBSTR(sale_date, 1, 4)
ORDER BY sales_year;


-- 6. Discount analysis
SELECT
    CASE
        WHEN discount = 0 THEN 'No Discount'
        WHEN discount <= 0.05 THEN 'Up to 5%'
        WHEN discount <= 0.10 THEN '6% to 10%'
        WHEN discount <= 0.15 THEN '11% to 15%'
        ELSE 'Above 15%'
    END AS discount_category,
    COUNT(*) AS transaction_count,
    ROUND(AVG(revenue), 2) AS average_revenue,
    ROUND(AVG(profit), 2) AS average_profit
FROM sales
GROUP BY discount_category
ORDER BY MIN(discount);
