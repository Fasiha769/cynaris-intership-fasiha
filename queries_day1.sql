

-- Query 1: Display all sales
SELECT * FROM sales;

-- Query 2: Display customer names and cities
SELECT customer_name, city FROM sales;

-- Query 3: Sales above 15000
SELECT * FROM sales WHERE amount > 15000;

-- Query 4: AND operator
SELECT * FROM sales
WHERE city = 'Hubli' AND amount > 10000;

-- Query 5: OR operator
SELECT * FROM sales
WHERE city = 'Hubli' OR city = 'Pune';

-- Query 6: NOT operator
SELECT * FROM sales
WHERE NOT city = 'Bangalore';

-- Query 7: LIKE operator
SELECT * FROM sales
WHERE customer_name LIKE 'A%';

-- Query 8: IN operator
SELECT * FROM sales
WHERE city IN ('Hubli', 'Pune');

-- Query 9: BETWEEN operator
SELECT * FROM sales
WHERE amount BETWEEN 10000 AND 30000;

-- Query 10: IS NULL operator
SELECT * FROM sales
WHERE email IS NULL;
