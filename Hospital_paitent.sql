-- =====================================================================
-- CASE STUDY 2: HOSPITAL PATIENT RECORDS MANAGEMENT
-- Lifecycle: CREATE DB -> CREATE TABLE -> CRUD -> DROP DB
-- =====================================================================

-- 1. Create and select the database
CREATE DATABASE hospital_db;
USE hospital_db;

-- 2. Create the patients table
CREATE TABLE patients (
    patient_id INT PRIMARY KEY,
    full_name VARCHAR(80) NOT NULL,
    age INT,
    ward VARCHAR(40),
    diagnosis VARCHAR(100),
    admitted BOOLEAN DEFAULT TRUE
);

-- 3. CREATE: Register incoming patients
INSERT INTO patients (patient_id, full_name, age, ward, diagnosis, admitted) VALUES
(201, 'Riya Verma', 34, 'General', 'Seasonal Flu', TRUE),
(202, 'Aman Joshi', 58, 'Cardiology', 'Hypertension', TRUE),
(203, 'Sneha Nair', 27, 'Orthopedics', 'Fractured Wrist', TRUE),
(204, 'Kabir Mehta', 45, 'Neurology', 'Migraine', TRUE),
(205, 'Priya Deshmukh', 62, 'General', 'Pneumonia', TRUE);

-- 4. READ: List all patient records
SELECT * FROM patients;

-- 5. READ: Find all patients currently admitted in General ward
SELECT patient_id, full_name, diagnosis
FROM patients
WHERE ward = 'General' AND admitted = TRUE;

-- 6. READ: Sort patients by age (oldest first)
SELECT full_name, age, ward
FROM patients
ORDER BY age DESC;

-- 7. UPDATE: Transfer Priya Deshmukh to ICU for closer monitoring
UPDATE patients
SET ward = 'ICU'
WHERE patient_id = 205;

-- 8. UPDATE: Update diagnosis for Kabir Mehta after lab results
UPDATE patients
SET diagnosis = 'Chronic Tension Headache'
WHERE patient_id = 204;

-- 9. UPDATE: Mark Riya Verma as discharged
UPDATE patients
SET admitted = FALSE
WHERE patient_id = 201;

-- 10. DELETE: Archive/remove discharged patient record
DELETE FROM patients
WHERE admitted = FALSE;

-- 11. READ: Verify remaining active patients
SELECT * FROM patients ORDER BY patient_id;

-- 12. Cleanup: Drop table and database
DROP TABLE patients;
DROP DATABASE hospital_db;