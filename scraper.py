"""
Job Market Web Scraping & Analysis
-----------------------------------
Scrapes job postings (title, company, location, posted date, tags) from
https://realpython.github.io/fake-jobs/ — a public static site built
specifically for scraping practice — and saves them to data/jobs_raw.csv.

Requires internet access to run:
    pip install requests beautifulsoup4
    python3 scraper.py

If you point this at a different job board, only the CSS selectors in
`parse_job_card()` need to change — the rest of the pipeline stays the same.
"""
import csv
import time
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://realpython.github.io/fake-jobs/"
OUTPUT_FILE = "data/jobs_raw.csv"


def fetch_page(url: str) -> BeautifulSoup:
    headers = {"User-Agent": "Mozilla/5.0 (educational scraping project)"}
    resp = requests.get(url, headers=headers, timeout=10)
    resp.raise_for_status()
    return BeautifulSoup(resp.text, "html.parser")


def parse_job_card(card) -> dict:
    title = card.find("h2", class_="title").get_text(strip=True)
    company = card.find("h3", class_="company").get_text(strip=True)
    location = card.find("p", class_="location").get_text(strip=True)
    date_posted = card.find("time")["datetime"]
    return {
        "title": title,
        "company": company,
        "location": location,
        "date_posted": date_posted,
    }


def scrape_all_jobs():
    soup = fetch_page(BASE_URL)
    cards = soup.find_all("div", class_="card-content")

    jobs = []
    for card in cards:
        try:
            jobs.append(parse_job_card(card))
        except AttributeError:
            continue  # skip malformed cards
        time.sleep(0.1)  # be polite to the server

    return jobs


def save_to_csv(jobs, path=OUTPUT_FILE):
    if not jobs:
        print("No jobs scraped.")
        return
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=jobs[0].keys())
        writer.writeheader()
        writer.writerows(jobs)
    print(f"Saved {len(jobs)} jobs -> {path}")


if __name__ == "__main__":
    jobs = scrape_all_jobs()
    save_to_csv(jobs)
