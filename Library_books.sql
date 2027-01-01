-- =====================================================================
-- CASE STUDY 3: LIBRARY BOOK TRACKER SYSTEM
-- Lifecycle: CREATE DB -> CREATE TABLE -> CRUD -> DROP DB
-- =====================================================================

-- 1. Create and select the database
CREATE DATABASE library_db;
USE library_db;

-- 2. Create the books table
CREATE TABLE books (
    isbn VARCHAR(20) PRIMARY KEY,
    title VARCHAR(100) NOT NULL,
    author VARCHAR(60),
    genre VARCHAR(40),
    published_year INT,
    status VARCHAR(20) DEFAULT 'Available'
);

-- 3. CREATE: Add new books to the catalog
INSERT INTO books (isbn, title, author, genre, published_year, status) VALUES
('978-0132350884', 'Clean Code', 'Robert C. Martin', 'Technology', 2008, 'Available'),
('978-0201633610', 'Design Patterns', 'Erich Gamma', 'Technology', 1994, 'Available'),
('978-0134685991', 'Effective Java', 'Joshua Bloch', 'Technology', 2018, 'Borrowed'),
('978-0062316097', 'Sapiens', 'Yuval Noah Harari', 'History', 2011, 'Available'),
('978-0451524935', '1984', 'George Orwell', 'Fiction', 1949, 'Reserved');

-- 4. READ: Display the entire catalog
SELECT * FROM books;

-- 5. READ: Find all available books ready to borrow
SELECT isbn, title, author
FROM books
WHERE status = 'Available'
ORDER BY title ASC;

-- 6. READ: Filter Technology books published after 2000
SELECT title, author, published_year
FROM books
WHERE genre = 'Technology' AND published_year > 2000;

-- 7. UPDATE: Mark 'Clean Code' as borrowed by a member
UPDATE books
SET status = 'Borrowed'
WHERE isbn = '978-0132350884';

-- 8. UPDATE: Change '1984' from Reserved back to Available
UPDATE books
SET status = 'Available'
WHERE isbn = '978-0451524935';

-- 9. UPDATE: Fix a metadata detail (update genre label)
UPDATE books
SET genre = 'Non-Fiction'
WHERE isbn = '978-0062316097';

-- 10. DELETE: Remove a damaged/retired book from inventory
DELETE FROM books
WHERE isbn = '978-0201633610';

-- 11. READ: Verify final library inventory
SELECT * FROM books ORDER BY published_year DESC;

-- 12. Cleanup: Drop table and database
DROP TABLE books;
DROP DATABASE library_db;