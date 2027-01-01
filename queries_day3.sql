PRAGMA table_info(sales);
PRAGMA table_info(customers);
PRAGMA table_info(products);
SELECT
    COUNT(*) AS total_orders,
    SUM(quantity) AS total_quantity,
    AVG(unit_price) AS average_price,
    MAX(unit_price) AS highest_price,
    MIN(unit_price) AS lowest_price
FROM sales;
SELECT
    city,
    COUNT(*) AS total_orders,
    SUM(quantity) AS total_quantity,
    SUM(quantity * unit_price) AS total_sales
FROM sales
GROUP BY city
ORDER BY total_sales DESC;
PRAGMA table_info(products);
SELECT
    products.category,
    COUNT(*) AS total_orders,
    SUM(sales.quantity) AS total_quantity,
    SUM(sales.quantity * sales.unit_price) AS total_sales
FROM sales
INNER JOIN products
ON sales.product_id = products.product_id
GROUP BY products.category
ORDER BY total_sales DESC;
DROP TABLE products;
PRAGMA table_info(products);
SELECT
    products.category,
    COUNT(*) AS total_orders,
    SUM(sales.quantity) AS total_quantity,
    SUM(sales.quantity * sales.unit_price) AS total_sales
FROM sales
INNER JOIN products
ON sales.product_id = products.product_id
GROUP BY products.category
ORDER BY total_sales DESC;
SELECT
    strftime('%Y-%m', order_date) AS sales_month,
    COUNT(*) AS total_orders,
    SUM(quantity * unit_price) AS total_sales
FROM sales
GROUP BY strftime('%Y-%m', order_date)
ORDER BY sales_month;
SELECT
    city,
    SUM(quantity * unit_price) AS total_sales
FROM sales
GROUP BY city
HAVING SUM(quantity * unit_price) > 10000
ORDER BY total_sales DESC;
SELECT
    order_id,
    city,
    quantity * unit_price AS order_value,
    SUM(quantity * unit_price) OVER (PARTITION BY city) AS city_total_sales
FROM sales
LIMIT 20;