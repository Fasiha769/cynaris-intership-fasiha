-- INNER JOIN
SELECT sales.order_id, sales.customer_id
FROM sales
INNER JOIN customers
ON sales.customer_id = customers.customer_id
LIMIT 10;

-- LEFT JOIN
SELECT sales.order_id, sales.customer_id
FROM sales
LEFT JOIN customers
ON sales.customer_id = customers.customer_id
LIMIT 10;

-- RIGHT JOIN
SELECT sales.order_id, sales.customer_id
FROM sales
RIGHT JOIN customers
ON sales.customer_id = customers.customer_id
LIMIT 10;

-- FULL OUTER JOIN
SELECT sales.order_id, sales.customer_id
FROM sales
FULL OUTER JOIN customers
ON sales.customer_id = customers.customer_id
LIMIT 10;

-- Check repeated customer records in sales
SELECT customer_id, COUNT(*) AS total_records
FROM sales
GROUP BY customer_id
HAVING COUNT(*) > 1;

-- SELF JOIN
SELECT
    s1.customer_id,
    s1.order_id AS first_order,
    s2.order_id AS second_order
FROM sales s1
INNER JOIN sales s2
ON s1.customer_id = s2.customer_id
WHERE s1.order_id < s2.order_id
LIMIT 10;