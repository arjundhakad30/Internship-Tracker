import pandas as pd
from job_scrapers.linkedin_scraper import scrape_linkedin
from job_scrapers.internshala_scraper import scrape_internshala
from job_scrapers.indeed_scraper import scrape_indeed

DOMAINS = [
    "data science",
    "machine learning",
    "web development",
    "cyber security",
    "python"
]

SCRAPERS = {
    "LinkedIn": scrape_linkedin,
    "Internshala": scrape_internshala,
    "Indeed": scrape_indeed
}

def collect_all():
    all_data = []

    for domain in DOMAINS:
        for platform, scraper in SCRAPERS.items():
            try:
                df = scraper(domain)
                if not df.empty:
                    all_data.append(df)
            except Exception as e:
                print(f"Error {platform} {domain}: {e}")

    if all_data:
        final_df = pd.concat(all_data, ignore_index=True)
        final_df.drop_duplicates(subset=["title", "company", "link"], inplace=True)
        final_df.to_csv("data/internships.csv", index=False)

if __name__ == "__main__":
    collect_all()
