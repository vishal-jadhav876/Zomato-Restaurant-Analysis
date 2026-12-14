SELECT *
FROM zomato_restaurants
LIMIT 10;

SELECT COUNT(*) AS total_restaurants
FROM zomato_restaurants;

SELECT column_name, data_type
FROM information_schema.columns
WHERE table_name = 'zomato_restaurants';

SELECT
    AVG("Rating") AS average_rating,
    AVG("Average_Cost_for_two") AS average_cost,
    SUM("Votes") AS total_votes
FROM zomato_restaurants;

SELECT
    "City",
    COUNT(*) AS total_restaurants
FROM zomato_restaurants
GROUP BY "City"
ORDER BY total_restaurants DESC
LIMIT 10;

SELECT
    "RestaurantName",
    "City",
    "Votes",
    "Rating"
FROM zomato_restaurants
ORDER BY "Votes" DESC
LIMIT 10;

SELECT
    "RestaurantName",
    "City",
    "Rating",
    "Votes"
FROM zomato_restaurants
WHERE "Rating" >= 4.5
ORDER BY "Rating" DESC, "Votes" DESC
LIMIT 20;

SELECT
    "Has_Online_delivery",
    COUNT(*) AS total_restaurants
FROM zomato_restaurants
GROUP BY "Has_Online_delivery";

SELECT
    "City",
    COUNT(*) AS total_restaurants,
    ROUND(AVG("Rating")::numeric, 2) AS average_rating
FROM zomato_restaurants
GROUP BY "City"
HAVING COUNT(*) >= 20
ORDER BY average_rating DESC;

SELECT
    "RestaurantName",
    "City",
    "Average_Cost_for_two"
FROM zomato_restaurants
ORDER BY "Average_Cost_for_two" DESC
LIMIT 10;

SELECT
    "Cuisines",
    COUNT(*) AS total_restaurants
FROM zomato_restaurants
GROUP BY "Cuisines"
ORDER BY total_restaurants DESC
LIMIT 15;

SELECT
    "Has_Online_delivery",
    COUNT(*) AS total_restaurants,
    ROUND(AVG("Rating")::numeric, 2) AS average_rating
FROM zomato_restaurants
GROUP BY "Has_Online_delivery";

