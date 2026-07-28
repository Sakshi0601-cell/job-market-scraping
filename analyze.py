"""
Cleans and analyzes data/jobs_raw.csv (from scraper.py or generate_demo_data.py)
and exports a cleaned dataset + summary stats for Excel/Power BI.

Run: python3 analyze.py
"""
import pandas as pd

df = pd.read_csv("data/jobs_raw.csv", parse_dates=["date_posted"])

# --- Cleaning ---
df["title"] = df["title"].str.strip()
df["company"] = df["company"].str.strip()
df["location"] = df["location"].str.strip()
df = df.drop_duplicates()
df["month_posted"] = df["date_posted"].dt.to_period("M").astype(str)

# Flag data-analyst-relevant roles vs adjacent roles
df["is_analyst_role"] = df["title"].str.contains("Analyst", case=False)

# --- Export cleaned dataset for Power BI / Excel ---
df.to_csv("data/jobs_clean.csv", index=False)

# --- Summary stats ---
print("Total postings:", len(df))
print("\nTop 5 job titles:")
print(df["title"].value_counts().head(5).to_string())

print("\nTop 5 locations:")
print(df["location"].value_counts().head(5).to_string())

print("\nPostings by month:")
print(df["month_posted"].value_counts().sort_index().to_string())

analyst_pct = 100 * df["is_analyst_role"].mean()
print(f"\n% of postings with 'Analyst' in title: {analyst_pct:.1f}%")

remote_pct = 100 * (df["location"] == "Remote").mean()
print(f"% of postings that are Remote: {remote_pct:.1f}%")
