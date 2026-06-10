import pandas as pd
import sqlite3
import os
#project root folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
#path to clean data
csv_file = os.path.join(
    BASE_DIR,
    "data",
    "processed",
    "jobs_with_skills.csv"
)

#path to database
db_file = os.path.join(BASE_DIR, "data", "database", "jobs.db")

#create database connection
conn = sqlite3.connect(db_file)

#read csv into dataframe
df = pd.read_csv(csv_file,skipinitialspace=True)

#save dataframe to sqlite
df.to_sql("jobs", conn, if_exists="replace", index=False)
print(f"len {len(df)} jobs saved to database successfully.")
#close connection
conn.close()