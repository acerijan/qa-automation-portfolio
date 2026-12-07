CREATE DATABASE qa_demo;
GO
USE qa_demo;
GO
CREATE TABLE customers (id INT PRIMARY KEY, name VARCHAR(50), email VARCHAR(80));
CREATE TABLE orders (id INT PRIMARY KEY, customer_id INT, total DECIMAL(8,2), status VARCHAR(20));
INSERT INTO customers VALUES (1,'Asha','asha@test.com'),(2,'Bikash','bikash@test.com'),(3,'Sita','sita@test.com');
INSERT INTO orders VALUES (1,1,49.99,'paid'),(2,1,15.00,'pending'),(3,2,99.50,'paid');

-- JOIN: orders with customer names
SELECT c.name, o.total, o.status
FROM customers c JOIN orders o ON o.customer_id = c.id;

-- LEFT JOIN: customers with no orders (data validation)
SELECT c.name FROM customers c
LEFT JOIN orders o ON o.customer_id = c.id
WHERE o.id IS NULL;

-- Subquery: customers whose orders exceed average
SELECT name FROM customers
WHERE id IN (SELECT customer_id FROM orders WHERE total > (SELECT AVG(total) FROM orders));

-- Validation: orphaned orders (should return 0 rows)
SELECT * FROM orders WHERE customer_id NOT IN (SELECT id FROM customers);

-- Validation: duplicate emails (should return 0 rows)
SELECT email, COUNT(*) FROM customers GROUP BY email HAVING COUNT(*) > 1;