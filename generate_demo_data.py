"""
Generates a synthetic 'scraped-style' jobs dataset (data/jobs_raw.csv) so the
analysis pipeline can be demonstrated without live internet access.

When you run scraper.py with internet access, it will overwrite
data/jobs_raw.csv with real scraped data in the exact same format —
analyze.py works unchanged either way.
"""
import csv
import random
from datetime import date, timedelta
from faker import Faker

fake = Faker()
random.seed(7)

TITLES = [
    "Data Analyst", "Senior Data Analyst", "Business Analyst",
    "Data Scientist", "Junior Data Analyst", "SQL Developer",
    "BI Developer", "Power BI Developer", "Data Engineer",
    "Reporting Analyst", "Marketing Data Analyst", "Financial Analyst",
]

LOCATIONS = [
    "Bangalore, India", "Mumbai, India", "Pune, India", "Vadodara, India",
    "Hyderabad, India", "Delhi, India", "Remote", "Ahmedabad, India",
    "Chennai, India", "Gurgaon, India",
]

N = 180
START = date(2025, 1, 1)

rows = []
for i in range(N):
    rows.append({
        "title": random.choice(TITLES),
        "company": fake.company(),
        "location": random.choice(LOCATIONS),
        "date_posted": (START + timedelta(days=random.randint(0, 545))).isoformat(),
    })

with open("data/jobs_raw.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print(f"Generated {len(rows)} rows -> data/jobs_raw.csv")
