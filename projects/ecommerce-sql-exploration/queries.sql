-- Revenue by category
SELECT category, SUM(amount) AS revenue FROM orders GROUP BY category ORDER BY revenue DESC;
-- Top customers (JOIN + GROUP BY)
SELECT c.customer_id, SUM(o.amount) AS total_spent FROM orders o
JOIN customers c ON c.customer_id=o.customer_id GROUP BY c.customer_id ORDER BY total_spent DESC LIMIT 10;
-- Monthly revenue with CTE
WITH monthly AS (SELECT month, SUM(amount) revenue FROM orders GROUP BY month)
SELECT * FROM monthly ORDER BY month;
-- Customers above average spend (subquery)
SELECT customer_id, SUM(amount) spent FROM orders GROUP BY customer_id
HAVING SUM(amount) > (SELECT AVG(amount)*5 FROM orders);
