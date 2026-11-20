
DROP TABLE IF EXISTS Employee;
DROP TABLE IF EXISTS Branch;

CREATE TABLE Branch (
    branch_id INT PRIMARY KEY,
    branch_name VARCHAR(50) NOT NULL
);

CREATE TABLE Employee (
    emp_id INT PRIMARY KEY,
    emp_name VARCHAR(50) NOT NULL,
    branch_id INT,
    FOREIGN KEY (branch_id) REFERENCES Branch(branch_id)
);

INSERT INTO Branch VALUES
(1, 'Pune'),
(2, 'Mumbai'),
(3, 'Delhi');

INSERT INTO Employee VALUES
(101, 'Alice', 1),
(102, 'Bob', 2),
(103, 'Charlie', NULL),
(104, 'David', 3),
(105, 'Eva', NULL);

-- INNER JOIN
SELECT e.emp_id, e.emp_name, b.branch_name
FROM Employee e
INNER JOIN Branch b
ON e.branch_id = b.branch_id;

-- LEFT JOIN
SELECT e.emp_id, e.emp_name, b.branch_name
FROM Employee e
LEFT JOIN Branch b
ON e.branch_id = b.branch_id;

-- RIGHT JOIN
SELECT e.emp_id, e.emp_name, b.branch_name
FROM Employee e
RIGHT JOIN Branch b
ON e.branch_id = b.branch_id;

-- FULL OUTER JOIN
SELECT e.emp_id, e.emp_name, b.branch_name
FROM Employee e
LEFT JOIN Branch b
ON e.branch_id = b.branch_id

UNION

SELECT e.emp_id, e.emp_name, b.branch_name
FROM Employee e
RIGHT JOIN Branch b
ON e.branch_id = b.branch_id;
