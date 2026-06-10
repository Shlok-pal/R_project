import subprocess
from datetime import datetime
import os

# Project root folder
BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

# Log file
log_file = os.path.join(
    BASE_DIR,
    "logs",
    "scraper.log"
)

# Logging function
def write_log(message):
    with open(
        log_file,
        "a",
        encoding="utf-8"
    ) as f:
        f.write(
            f"{datetime.now()} - {message}\n"
        )

print("=" * 50)
print("Starting Job Data Pipeline...")
print("=" * 50)

write_log("Starting Job Data Pipeline...")


# Step 1: Scrape Latest Jobs


print("\n[1/4] Fetching Latest Jobs...")

scraper_file = os.path.join(
    BASE_DIR,
    "scraper",
    "merojob_scraper.py"
)

subprocess.run(
    ["python", scraper_file],
    check=True
)

print("Jobs scraped successfully.")
write_log("Jobs scraped successfully.")


# Step 2: Clean Data

print("\n[2/4] Cleaning Job Data...")

clean_file = os.path.join(
    BASE_DIR,
    "processing",
    "clean_data.py"
)

subprocess.run(
    ["python", clean_file],
    check=True
)

print("Job data cleaned successfully.")
write_log("Job data cleaned successfully.")


# Step 3: Extract Skills
print("\n[3/4] Extracting Skills...")

skills_file = os.path.join(
    BASE_DIR,
    "processing",
    "extract_skills.py"
)

subprocess.run(
    ["python", skills_file],
    check=True
)

print("Skills extracted successfully.")
write_log("Skills extracted successfully.")


# Step 4: Update Database


print("\n[4/4] Updating Database...")

db_file = os.path.join(
    BASE_DIR,
    "database",
    "sqlite_manager.py"
)

subprocess.run(
    ["python", db_file],
    check=True
)

print("Database updated successfully.")
write_log("Database updated successfully.")

write_log("Pipeline Completed Successfully.")

print("\nPipeline Completed Successfully!")
print("=" * 50)
