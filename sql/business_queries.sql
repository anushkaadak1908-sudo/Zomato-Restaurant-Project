-- ==============================================================================
-- ZOMATO RESTAURANT ANALYSIS: SQL BUSINESS QUERIES
-- Beginner-friendly SQL queries to answer core business questions
-- Table Name: zomato_cleaned (780 records, 7 columns)
-- ==============================================================================

-- ------------------------------------------------------------------------------
-- Query 1: Total number of restaurants, average rating, and average cost
-- ------------------------------------------------------------------------------
SELECT 
    COUNT(*) AS total_restaurants,
    ROUND(AVG(rating), 2) AS average_rating,
    ROUND(AVG(cost), 0) AS average_cost_for_two,
    SUM(votes) AS total_votes
FROM zomato_cleaned;

-- ------------------------------------------------------------------------------
-- Query 2: Find top 10 highest-rated restaurants (with at least 500 votes)
-- ------------------------------------------------------------------------------
SELECT 
    restaurant_name,
    restaurant_type,
    rating,
    votes,
    cost
FROM zomato_cleaned
WHERE votes >= 500
ORDER BY rating DESC, votes DESC
LIMIT 10;

-- ------------------------------------------------------------------------------
-- Query 3: Find top 10 most popular restaurants by total votes
-- ------------------------------------------------------------------------------
SELECT 
    restaurant_name,
    restaurant_type,
    votes,
    rating,
    cost
FROM zomato_cleaned
ORDER BY votes DESC
LIMIT 10;

-- ------------------------------------------------------------------------------
-- Query 4: Find top 10 most expensive restaurants for dining
-- ------------------------------------------------------------------------------
SELECT 
    restaurant_name,
    restaurant_type,
    cost AS cost_for_two,
    rating,
    table_booking
FROM zomato_cleaned
ORDER BY cost DESC
LIMIT 10;

-- ------------------------------------------------------------------------------
-- Query 5: Find top 10 budget-friendly restaurants (Rating >= 4.0 and Cost <= 400)
-- ------------------------------------------------------------------------------
SELECT 
    restaurant_name,
    restaurant_type,
    rating,
    cost,
    votes
FROM zomato_cleaned
WHERE rating >= 4.0 AND cost <= 400
ORDER BY rating DESC, votes DESC
LIMIT 10;

-- ------------------------------------------------------------------------------
-- Query 6: Count number of restaurants and average cost by restaurant type
-- ------------------------------------------------------------------------------
SELECT 
    restaurant_type,
    COUNT(*) AS total_outlets,
    ROUND(AVG(cost), 0) AS avg_cost,
    ROUND(AVG(rating), 2) AS avg_rating
FROM zomato_cleaned
GROUP BY restaurant_type
ORDER BY total_outlets DESC;

-- ------------------------------------------------------------------------------
-- Query 7: How many restaurants offer online ordering?
-- ------------------------------------------------------------------------------
SELECT 
    online_order,
    COUNT(*) AS restaurant_count,
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM zomato_cleaned), 1) AS percentage_share
FROM zomato_cleaned
GROUP BY online_order;

-- ------------------------------------------------------------------------------
-- Query 8: Compare average rating of restaurants with vs without online ordering
-- ------------------------------------------------------------------------------
SELECT 
    online_order,
    COUNT(*) AS total_restaurants,
    ROUND(AVG(rating), 2) AS average_rating,
    ROUND(AVG(cost), 0) AS average_cost
FROM zomato_cleaned
GROUP BY online_order;

-- ------------------------------------------------------------------------------
-- Query 9: How many restaurants offer table booking?
-- ------------------------------------------------------------------------------
SELECT 
    table_booking,
    COUNT(*) AS restaurant_count,
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM zomato_cleaned), 1) AS percentage_share,
    ROUND(AVG(cost), 0) AS avg_cost_for_two
FROM zomato_cleaned
GROUP BY table_booking;

-- ------------------------------------------------------------------------------
-- Query 10: Compare average rating of restaurants with vs without table booking
-- ------------------------------------------------------------------------------
SELECT 
    table_booking,
    ROUND(AVG(rating), 2) AS average_rating,
    ROUND(AVG(cost), 0) AS average_cost,
    ROUND(AVG(votes), 0) AS average_votes
FROM zomato_cleaned
GROUP BY table_booking;

-- ------------------------------------------------------------------------------
-- Query 11: Group restaurants into budget tiers (Budget, Mid-Range, Luxury)
-- ------------------------------------------------------------------------------
SELECT 
    CASE 
        WHEN cost <= 400 THEN 'Budget Friendly (<= 400)'
        WHEN cost <= 800 THEN 'Mid-Range (401 - 800)'
        WHEN cost <= 1500 THEN 'Premium (801 - 1500)'
        ELSE 'Luxury (> 1500)'
    END AS budget_category,
    COUNT(*) AS restaurant_count,
    ROUND(AVG(rating), 2) AS avg_rating
FROM zomato_cleaned
GROUP BY budget_category
ORDER BY avg_rating DESC;

-- ------------------------------------------------------------------------------
-- Query 12: Group restaurants into rating quality tiers
-- ------------------------------------------------------------------------------
SELECT 
    CASE 
        WHEN rating >= 4.5 THEN 'Exceptional (4.5 - 5.0)'
        WHEN rating >= 4.0 THEN 'Very Good (4.0 - 4.4)'
        WHEN rating >= 3.5 THEN 'Good (3.5 - 3.9)'
        ELSE 'Average (< 3.5)'
    END AS rating_tier,
    COUNT(*) AS restaurant_count,
    ROUND(AVG(cost), 0) AS avg_cost
FROM zomato_cleaned
GROUP BY rating_tier
ORDER BY avg_cost DESC;

-- ------------------------------------------------------------------------------
-- Query 13: Combined service analysis (Online Order AND Table Booking)
-- ------------------------------------------------------------------------------
SELECT 
    online_order,
    table_booking,
    COUNT(*) AS total_restaurants,
    ROUND(AVG(rating), 2) AS avg_rating,
    ROUND(AVG(cost), 0) AS avg_cost
FROM zomato_cleaned
GROUP BY online_order, table_booking
ORDER BY avg_rating DESC;

-- ------------------------------------------------------------------------------
-- Query 14: Top 1 highest-rated restaurant for each restaurant type
-- ------------------------------------------------------------------------------
WITH RankedType AS (
    SELECT 
        restaurant_name,
        restaurant_type,
        rating,
        votes,
        cost,
        ROW_NUMBER() OVER (PARTITION BY restaurant_type ORDER BY rating DESC, votes DESC) AS rank_no
    FROM zomato_cleaned
)
SELECT 
    restaurant_type,
    restaurant_name,
    rating,
    votes,
    cost
FROM RankedType
WHERE rank_no = 1
ORDER BY rating DESC;

-- ------------------------------------------------------------------------------
-- Query 15: Average engagement (votes) per restaurant type
-- ------------------------------------------------------------------------------
SELECT 
    restaurant_type,
    COUNT(*) AS total_outlets,
    ROUND(AVG(votes), 0) AS avg_votes_per_restaurant
FROM zomato_cleaned
GROUP BY restaurant_type
ORDER BY avg_votes_per_restaurant DESC;

-- ------------------------------------------------------------------------------
-- Query 16: Hidden gems (High rating >= 4.2 but low votes < 200)
-- ------------------------------------------------------------------------------
SELECT 
    restaurant_name,
    restaurant_type,
    rating,
    votes,
    cost
FROM zomato_cleaned
WHERE rating >= 4.2 AND votes < 200
ORDER BY rating DESC
LIMIT 10;
