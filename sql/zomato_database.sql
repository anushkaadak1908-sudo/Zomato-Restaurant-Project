-- ==============================================================================
-- ZOMATO DATABASE SETUP (DDL)
-- Simple SQL commands to create database, table, and load data
-- ==============================================================================

-- 1. Create and select the database
CREATE DATABASE IF NOT EXISTS zomato_db;
USE zomato_db;

-- 2. Drop table if it already exists
DROP TABLE IF EXISTS zomato_cleaned;

-- 3. Create the clean table with 7 columns
CREATE TABLE zomato_cleaned (
    restaurant_name VARCHAR(150),
    online_order VARCHAR(10),
    table_booking VARCHAR(10),
    rating DECIMAL(2, 1),
    votes INT,
    restaurant_type VARCHAR(100),
    cost INT
);

-- 4. Load data from CSV (Sample command for MySQL)
-- LOAD DATA INFILE 'Zomato_cleaned.csv'
-- INTO TABLE zomato_cleaned
-- FIELDS TERMINATED BY ','
-- LINES TERMINATED BY '\n'
-- IGNORE 1 ROWS;

-- 5. Verify data insertion
SELECT * FROM zomato_cleaned LIMIT 10;
