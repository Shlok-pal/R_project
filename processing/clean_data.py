import pandas as pd
import os

# Project root folder
BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

# Input file
raw_file = os.path.join(
    BASE_DIR,
    "data",
    "raw",
    "jobs_raw.csv"
)

# Output file
clean_file = os.path.join(
    BASE_DIR,
    "data",
    "processed",
    "jobs_clean.csv"
)

# Read raw data
df = pd.read_csv(raw_file)

print(f"Raw jobs: {len(df)}")

# Remove duplicate jobs
df = df.drop_duplicates()

# Remove leading/trailing spaces
df["title"] = df["title"].astype(str).str.strip()
df["company"] = df["company"].astype(str).str.strip()
df["location"] = df["location"].astype(str).str.strip()

# Convert salary columns
df["salary_min"] = pd.to_numeric(
    df["salary_min"],
    errors="coerce"
)

df["salary_max"] = pd.to_numeric(
    df["salary_max"],
    errors="coerce"
)

# Fill missing salary values with 0
df["salary_min"] = df["salary_min"].fillna(0)
df["salary_max"] = df["salary_max"].fillna(0)

# Save cleaned data
df.to_csv(
    clean_file,
    index=False
)

print(f"Clean jobs: {len(df)}")
print(f"Saved: {clean_file}")
