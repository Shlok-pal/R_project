import sqlite3
import pandas as pd
import os

# Project root folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Database path
db_file = os.path.join(BASE_DIR, "data", "processed", "jobs.db")

# Connect to database
conn = sqlite3.connect(db_file)

# Total jobs
total_jobs = pd.read_sql_query(
    "SELECT COUNT(*) as total_jobs FROM jobs",
    conn
)

# Top 10 locations
top_locations = pd.read_sql_query(
    """
    SELECT location, COUNT(*) as total_jobs
    FROM jobs
    GROUP BY location
    ORDER BY total_jobs DESC
    LIMIT 10
    """,
    conn
)

# Top 10 companies
top_companies = pd.read_sql_query(
    """
    SELECT company, COUNT(*) as total_jobs
    FROM jobs
    GROUP BY company
    ORDER BY total_jobs DESC
    LIMIT 10
    """,
    conn
)

print("\n========== JOB MARKET SUMMARY ==========")

print("\nTotal Jobs:")
print(total_jobs)

print("\nTop 10 Locations:")
print(top_locations)

print("\nTop 10 Companies:")
print(top_companies)

conn.close()
