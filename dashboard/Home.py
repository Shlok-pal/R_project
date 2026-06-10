import streamlit as st
import plotly.express as px
import sqlite3
import pandas as pd
import os

# Project root folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Database path
db_file = os.path.join(BASE_DIR, "data", "database", "jobs.db")

# Connect to SQLite
conn = sqlite3.connect(db_file)

# Read data
df = pd.read_sql_query("SELECT * FROM jobs", conn)

# Dashboard Title
st.title("🇳🇵 Nepali Job Market Analytics Dashboard")

# Search Box
search = st.text_input(
    "Search for jobs by title, company, or location:"
)

# Location Filter
locations = ["All"] + sorted(
    df["location"].dropna().unique().tolist()
)

selected_location = st.selectbox(
    "Select Location",
    locations
)

# Company Filter
companies = ["All"] + sorted(
    df["company"].dropna().unique().tolist()
)

selected_company = st.selectbox(
    "Select Company",
    companies
)

# Apply Filters
filtered_df = df.copy()

if search:
    filtered_df = filtered_df[
        filtered_df["title"].str.contains(search, case=False, na=False)
        | filtered_df["company"].str.contains(search, case=False, na=False)
        | filtered_df["location"].str.contains(search, case=False, na=False)
    ]

if selected_location != "All":
    filtered_df = filtered_df[
        filtered_df["location"] == selected_location
    ]

if selected_company != "All":
    filtered_df = filtered_df[
        filtered_df["company"] == selected_company
    ]

# Overview Section
st.subheader("Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Jobs", len(filtered_df))

with col2:
    st.metric(
        "Total Companies",
        filtered_df["company"].nunique()
    )

with col3:
    st.metric(
        "Total Locations",
        filtered_df["location"].nunique()
    )

st.divider()

# Salary Analysis
salary_df = filtered_df.copy()

salary_df["salary_min"] = pd.to_numeric(
    salary_df["salary_min"],
    errors="coerce"
)

salary_df["salary_max"] = pd.to_numeric(
    salary_df["salary_max"],
    errors="coerce"
)

avg_salary = salary_df["salary_min"].mean()
max_salary = salary_df["salary_max"].max()

st.subheader("Salary Insights")

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Average Minimum Salary",
        f"NPR {avg_salary:,.0f}"
    )

with col2:
    st.metric(
        "Highest Salary",
        f"NPR {max_salary:,.0f}"
    )

st.divider()

# Top Paying Jobs
st.subheader("Top 10 Highest Paying Jobs")

top_paying_jobs = (
    salary_df[
        salary_df["salary_max"].notna()
    ]
    .sort_values(
        by="salary_max",
        ascending=False
    )
    [
        [
            "title",
            "company",
            "location",
            "salary_max"
        ]
    ]
    .head(10)
)

st.dataframe(top_paying_jobs)

# Salary Distribution
st.divider()

st.subheader("Salary Distribution")

salary_distribution = salary_df.dropna(
    subset=["salary_max"]
)

fig_salary = px.histogram(
    salary_distribution,
    x="salary_max",
    nbins=20,
    title="Salary Distribution"
)

st.plotly_chart(
    fig_salary,
    use_container_width=True
)

# Top Locations
st.divider()

st.subheader("Top 10 Locations")

top_locations = (
    filtered_df.groupby("location")
    .size()
    .reset_index(name="total_jobs")
    .sort_values("total_jobs", ascending=False)
    .head(10)
)

fig_locations = px.bar(
    top_locations,
    x="location",
    y="total_jobs",
    title="Top 10 Locations"
)

st.plotly_chart(
    fig_locations,
    use_container_width=True
)

# Top Companies
st.divider()

st.subheader("Top 10 Companies Hiring")

top_companies = (
    filtered_df.groupby("company")
    .size()
    .reset_index(name="total_jobs")
    .sort_values("total_jobs", ascending=False)
    .head(10)
)

fig_companies = px.bar(
    top_companies,
    x="company",
    y="total_jobs",
    title="Top 10 Companies Hiring"
)

st.plotly_chart(
    fig_companies,
    use_container_width=True
)

# Job Levels
st.divider()

st.subheader("Job Levels")

job_levels = (
    filtered_df.groupby("job_level")
    .size()
    .reset_index(name="total_jobs")
)

fig_levels = px.bar(
    job_levels,
    x="job_level",
    y="total_jobs",
    title="Job Levels"
)

st.plotly_chart(
    fig_levels,
    use_container_width=True
)
# Top Skills Analysis

st.divider()

st.subheader(" Top Skills in Demand")

skills_df = filtered_df.copy()

skills_df = skills_df[
    skills_df["skills"].notna()
]

all_skills = []

for skill_list in skills_df["skills"]:

    skills = str(skill_list).split(",")

    for skill in skills:
        skill = skill.strip()

        if skill:
            all_skills.append(skill)

skills_count = (
    pd.Series(all_skills)
    .value_counts()
    .head(10)
    .reset_index()
)

skills_count.columns = [
    "Skill",
    "Count"
]

fig = px.bar(
    skills_count,
    x="Skill",
    y="Count",
    title="Top 10 Skills in Demand"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# Jobs Table
st.divider()

st.subheader("All Jobs")

st.dataframe(
    filtered_df,
    
)

# Close database connection
conn.close()
