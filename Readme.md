#  Nepali Job Portal Scraper Platform

An end-to-end Data Engineering and Analytics project that automatically collects job postings from Nepali job (mero jobs) portals, processes and enriches the data, stores it in a database, and visualizes job market insights through an interactive dashboard.

## Project Overview

The Nepali Job Portal Scraper Platform helps job seekers, students, recruiters, and analysts understand the current job market in Nepal through automated data collection and analytics.Used the API for fetching the real time job avaliable in the platform like mero job.

## links
https://nepali-job-scraper.streamlit.app/


The platform performs:

* Job Scraping
* Data Cleaning
* Skills Extraction
* Database Management
* Analytics Processing
* Dashboard Visualization
* Automated ETL Pipeline

##  Key Features

### Automated Job Scraping

* Scrapes job listings from MeroJob
* Extracts structured job information
* Stores raw job data

### Data Cleaning

* Removes duplicate records
* Handles missing values
* Standardizes data formats

### Skills Extraction

Automatically identifies skills from job titles such as:

* Programming
* React
* JavaScript
* Sales
* Management
* Engineering
* Human Resources
* Marketing
* Teaching

###  Database Integration

* SQLite Database
* Automated updates
* Efficient analytics queries

### Interactive Analytics Dashboard

Built using Streamlit and Plotly.

Dashboard includes:

* Job Search
* Location Filter
* Company Filter
* Overview Metrics
* Salary Insights
* Salary Distribution
* Top Paying Jobs
* Top Hiring Companies
* Top Job Locations
* Job Level Analysis
* Top Skills in Demand

### Automated ETL Pipeline

Single command execution:

```bash
python scheduler/auto_scraper.py

## Dashboard Analytics

### Overview Metrics

* Total Jobs
* Total Companies
* Total Locations

### Salary Analytics

* Average Salary
* Highest Salary
* Salary Distribution

### Hiring Analytics

* Top Hiring Companies
* Top Hiring Locations

### Job Analytics

* Job Level Distribution
* Top Paying Jobs

### Skills Analytics

* Top Skills in Demand
* Skills Frequency Analysis

## Technology Stack

### Programming Language

* Python

### Data Processing

* Pandas
* NumPy

### Web Scraping

* Requests
* BeautifulSoup
* LXML

### Database

* SQLite

### Dashboard

* Streamlit
* Plotly

### Automation

* Python Subprocess
* Logging

##  Installation

Clone the repository:

git clone https://github.com/renu-j/Nepali-Job-Portal-Scraper-.git

cd Nepali-Job-Portal-Scraper


Create a virtual environment:

```bash
python -m venv venv
```

Activate virtual environment:

### Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

##  Running the ETL Pipeline

Run:

```bash
python scheduler/auto_scraper.py
```

Output:

```text
[1/4] Fetching Latest Jobs
[2/4] Cleaning Job Data
[3/4] Extracting Skills
[4/4] Updating Database
```

##  Launch Dashboard

```bash
streamlit run dashboard/Home.py
```

Open browser:

```text
http://localhost:8501
```

---

## Example Business Questions Answered

This dashboard helps answer:

* Which companies are hiring the most?
* Which skills are most in demand?
* Which locations have the highest job opportunities?
* What are the highest-paying jobs?
* What is the salary distribution across jobs?
* What job levels dominate the market?

## Future Improvements

* Multi-job portal integration
* Real-time analytics
* Salary prediction
* Skills trend forecasting
* REST API integration
* Cloud deployment
* Machine Learning recommendations

## Learning Outcomes

This project demonstrates practical experience in:

* Data Engineering
* ETL Pipeline Design
* Data Analytics
* Dashboard Development
* Web Scraping
* Database Management
* Python Programming
* Data Visualization
* Automation Workflows


##  Author

Shlok Pal 

computer Engineer | Python Developer | Data Engineering Enthusiast


## License

This project is licensed under the MIT License.
