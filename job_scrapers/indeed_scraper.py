import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_indeed(domain):
    url = f"https://in.indeed.com/jobs?q={domain}+internship"
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    jobs = []

    cards = soup.find_all("div", class_="job_seen_beacon")
    for card in cards[:10]:
        title = card.find("h2").text.strip()
        company = card.find("span", class_="companyName")

        jobs.append({
            "title": title,
            "company": company.text if company else "Unknown",
            "domain": domain,
            "stipend": 0,
            "description": title,
            "website": "",
            "email": "",
            "source": "Indeed"
        })

    return pd.DataFrame(jobs)
