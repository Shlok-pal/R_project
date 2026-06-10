import pandas as pd
import os

# Project root folder
BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

# Input file
input_file = os.path.join(
    BASE_DIR,
    "data",
    "processed",
    "jobs_clean.csv"
)

# Output file
output_file = os.path.join(
    BASE_DIR,
    "data",
    "processed",
    "jobs_with_skills.csv"
)

# Read cleaned jobs
df = pd.read_csv(input_file)

def extract_skills(title):

    title = str(title).lower()

    skills = []

    if "developer" in title:
        skills.extend([
            "Programming",
            "JavaScript"
        ])

    if "frontend" in title:
        skills.append("React")

    if "backend" in title:
        skills.append("Backend Development")

    if "engineer" in title:
        skills.append("Engineering")

    if "network" in title:
        skills.append("Networking")

    if "teacher" in title:
        skills.append("Teaching")

    if "sales" in title:
        skills.append("Sales")

    if "manager" in title:
        skills.append("Management")

    if "marketing" in title:
        skills.append("Marketing")

    if "human resources" in title:
        skills.append("Human Resources")

    if "hr" in title:
        skills.append("Human Resources")

    if "accountant" in title:
        skills.append("Accounting")

    if "finance" in title:
        skills.append("Finance")

    if "data" in title:
        skills.append("Data Analysis")

    # Remove duplicates
    skills = list(set(skills))

    return ", ".join(skills)

# Create skills column
df["skills"] = df["title"].apply(
    extract_skills
)

# Save output
df.to_csv(
    output_file,
    index=False
)

print(
    f"Skills extracted for {len(df)} jobs."
)

print(
    extract_skills(
        "Experienced Frontend Developer"
    )
)

print(
    extract_skills(
        "Regional Sales Manager"
    )
)

print(
    extract_skills(
        "English Teacher"
    )
)

