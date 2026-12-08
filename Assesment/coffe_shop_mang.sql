
-- Project: Brew & Bean Cafe - Small POS & Inventory System
-- Author: Dev Team
-- Notes: Initial schema setup, sample data, and schema updates


-- 1. Setup the workspace
CREATE DATABASE IF NOT EXISTS cafe_pos;
USE cafe_pos;

-- 2. Create core tables with constraints built-in from the start
CREATE TABLE categories (
    category_id INT AUTO_INCREMENT PRIMARY KEY,
    category_name VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE menu_items (
    item_id INT AUTO_INCREMENT PRIMARY KEY,
    item_name VARCHAR(100) NOT NULL,
    category_id INT,
    price DECIMAL(6, 2) NOT NULL,
    is_available BOOLEAN DEFAULT TRUE,
    
    -- Prevent negative prices and link to categories
    CONSTRAINT chk_positive_price CHECK (price > 0),
    CONSTRAINT fk_item_category FOREIGN KEY (category_id) 
        REFERENCES categories(category_id) ON DELETE SET NULL
);

CREATE TABLE orders (
    order_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_name VARCHAR(80) DEFAULT 'Walk-in',
    order_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    total_amount DECIMAL(8, 2) NOT NULL DEFAULT 0.00
);

-- 3. Populate with realistic test data so we can test queries
INSERT INTO categories (category_name) 
VALUES ('Hot Coffee'), ('Iced Drinks'), ('Pastries');

INSERT INTO menu_items (item_name, category_id, price) VALUES 
('Espresso', 1, 2.50),
('Cappuccino', 1, 4.00),
('Iced Caramel Latte', 2, 4.75),
('Butter Croissant', 3, 3.25);

INSERT INTO orders (customer_name, total_amount) VALUES 
('Sarah Jenkins', 7.25),
('Walk-in', 4.75);

-- SCENARIO: Two weeks later, the cafe owner wants a few changes
-- (This is where ALTER TABLE is actually used in real life)

-- Owner wants to track calories for health-conscious customers
ALTER TABLE menu_items 
ADD COLUMN calories INT DEFAULT 0;

-- Update existing items with calorie counts
UPDATE menu_items SET calories = 5 WHERE item_name = 'Espresso';
UPDATE menu_items SET calories = 280 WHERE item_name = 'Butter Croissant';

-- Owner realizes 'Walk-in' isn't enough; wants customer phone numbers for loyalty points
ALTER TABLE orders 
ADD COLUMN customer_phone VARCHAR(15);

-- Oops, 15 chars isn't enough for international numbers with country codes. Expand it.
ALTER TABLE orders 
MODIFY COLUMN customer_phone VARCHAR(25);

-- ==========================================================
-- DAILY OPERATIONS: Queries the app actually runs
-- ==========================================================

-- Get the active menu grouped nicely with category names
SELECT 
    m.item_name AS Item, 
    c.category_name AS Category, 
    m.price AS Price,
    m.calories AS Calories
FROM menu_items m
JOIN categories c ON m.category_id = c.category_id
WHERE m.is_available = TRUE
ORDER BY c.category_name, m.price;

-- Check today's revenue
SELECT 
    COUNT(order_id) AS total_orders, 
    SUM(total_amount) AS daily_revenue 
FROM orders 
WHERE DATE(order_date) = CURDATE();