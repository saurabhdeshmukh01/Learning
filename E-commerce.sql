-- =====================================================================
-- CASE STUDY 1: E-COMMERCE INVENTORY MANAGEMENT SYSTEM
-- Lifecycle: CREATE DB -> CREATE TABLE -> CRUD -> DROP DB
-- =====================================================================

-- 1. Create and select the database
CREATE DATABASE ecommerce_db;
USE ecommerce_db;

-- 2. Create the products table
CREATE TABLE products (
    product_id INT PRIMARY KEY,
    name VARCHAR(80) NOT NULL,
    category VARCHAR(40),
    price DECIMAL(10, 2) NOT NULL,
    stock INT DEFAULT 0,
    is_active BOOLEAN DEFAULT TRUE
);

-- 3. CREATE: Insert initial product catalog
INSERT INTO products (product_id, name, category, price, stock, is_active) VALUES
(101, 'Mechanical Keyboard', 'Electronics', 79.99, 25, TRUE),
(102, 'Wireless Mouse', 'Electronics', 29.50, 40, TRUE),
(103, 'Ergonomic Chair', 'Furniture', 199.00, 10, TRUE),
(104, 'USB-C Hub', 'Accessories', 35.00, 50, TRUE),
(105, 'Desk Lamp', 'Furniture', 24.99, 15, TRUE);
(106, 'Ergonomic Chair', 'Furniture', 199.00, 10, TRUE),
(107, 'USB-C Hub', 'Accessories', 35.00, 50, TRUE),

-- 4. READ: Inspect all products
SELECT * FROM products;

-- 5. READ: Filter active electronics under $100
SELECT name, price, stock
FROM products
WHERE category = 'Electronics' AND price < 100.00 AND is_active = TRUE
ORDER BY price ASC;

-- 6. READ: Check low-stock items (stock less than 20)
SELECT product_id, name, stock
FROM products
WHERE stock < 20;

-- 7. UPDATE: Reduce stock after 5 keyboards are sold
UPDATE products
SET stock = stock - 5
WHERE product_id = 101;

-- 8. UPDATE: Apply a 10% discount to Furniture items
UPDATE products
SET price = ROUND(price * 0.90, 2)
WHERE category = 'Furniture';

-- 9. UPDATE: Mark a product as inactive instead of deleting immediately
UPDATE products
SET is_active = FALSE
WHERE product_id = 105;

-- 10. DELETE: Remove a discontinued accessory
DELETE FROM products
WHERE product_id = 104;

-- 11. READ: Verify final state of the catalog
SELECT * FROM products ORDER BY product_id;

-- 12. Cleanup: Drop table and database
DROP TABLE products;
DROP DATABASE ecommerce_db;