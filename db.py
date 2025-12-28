import pandas as pd
from sqlalchemy import create_engine

# -----------------------------
# MySQL connection details
# -----------------------------
DB_USER = 'root'
DB_PASSWORD = ''
DB_HOST = 'localhost'
DB_NAME = 'zomato'

# -----------------------------
# Create MySQL connection
# -----------------------------
engine = create_engine(
    f'mysql+mysqlconnector://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}'
)

# -----------------------------
# Query 1: Top 5 delivery restaurants by votes
# -----------------------------
query1 = """
SELECT 
    name,
    MAX(votes) AS votes
FROM zomato
WHERE online_order = 'Yes'
GROUP BY name
ORDER BY votes DESC
LIMIT 5;
"""

# -----------------------------
# Query 2: Top 5 delivery restaurants in Banashankari by rating
# -----------------------------
query2 = """
SELECT
    name,
    rating,
    votes
FROM zomato
WHERE location = 'Banashankari'
  AND online_order = 'Yes'
ORDER BY rating DESC, votes DESC
LIMIT 5;
"""

# -----------------------------
# Cheapest and costliest restaurants in Indiranagar
# -----------------------------  

query3 = """
SELECT name, rating, approx_cost
FROM zomato
WHERE location = 'Indiranagar'
AND approx_cost = (SELECT MIN(approx_cost) FROM zomato WHERE location = 'Indiranagar')
   OR approx_cost = (SELECT MAX(approx_cost) FROM zomato WHERE location = 'Indiranagar');
"""
# -----------------------------
# Total votes by online order availability
# -----------------------------

query4 = """
SELECT 
    online_order,
    SUM(votes) AS total_votes
FROM zomato
GROUP BY online_order;
"""

# -----------------------------
# Execute queries
# -----------------------------
top_5_delivery_restaurants = pd.read_sql(query1, engine)
top5_banashankari = pd.read_sql(query2, engine)
cheapest_and_costliest_indiranagar = pd.read_sql(query3, engine)
votes_by_online_order = pd.read_sql(query4, engine)
# -----------------------------
# Display results
# -----------------------------
print("📌 Top 5 Delivery Restaurants by Votes:")
print(top_5_delivery_restaurants)

print("\n📌 Top 5 Delivery Restaurants in Banashankari by Rating:")
print(top5_banashankari)

print("\n📌 Cheapest and Costliest Restaurants in Indiranagar:")
print(cheapest_and_costliest_indiranagar)

print("\n📌 Total Votes by Online Order Availability:")
print(votes_by_online_order)

#print(f"✅ Data inserted into table '{TABLE_NAME}' in database '{DB_NAME}'")
