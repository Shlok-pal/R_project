import requests
import pandas as pd
import os

# Project root folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Raw data folder
RAW_DIR = os.path.join(BASE_DIR, "data", "raw")
os.makedirs(RAW_DIR, exist_ok=True)

all_jobs = []

page = 1
page_size = 50

while True:

    url = f"https://api.merojob.com/api/v1/jobs/?page={page}&page_size={page_size}"

    print(f"Fetching Page {page}...")

    response = requests.get(url)
    data = response.json()

    # Stop when no jobs remain
    if not data["results"]:
        print("No more jobs found.")
        break

    for job in data["results"]:

        all_jobs.append({
            "title": job["title"],
            "company": job["client"]["client_name"],
            "location": job["job_locations"][0]["address"] if job["job_locations"] else "N/A",
            "job_level": job["job_level"],
            "salary_min": job["offered_salary"]["minimum"] if job["offered_salary"] else None,
            "salary_max": job["offered_salary"]["maximum"] if job["offered_salary"] else None,
            "deadline": job["deadline"]
        })

    page += 1

# Convert to DataFrame
df = pd.DataFrame(all_jobs)

# Save CSV
save_path = os.path.join(RAW_DIR, "jobs_raw.csv")
df.to_csv(save_path, index=False)

print("\n========== SUMMARY ==========")
print(f"Total Jobs Scraped: {len(df)}")
print(f"Saved To: {save_path}")