import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_internshala(domain):
    url = f"https://internshala.com/internships/{domain}-internship"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    internships = []

    cards = soup.find_all("div", class_="internship_meta")
    for card in cards[:10]:
        try:
            title = card.find("h3").text.strip()
            company = card.find("p", class_="company-name").text.strip()

            internships.append({
                "title": title,
                "company": company,
                "domain": domain,
                "stipend": 0,
                "description": title,
                "website": "",
                "email": "",
                "source": "Internshala"
            })
        except:
            pass

    return pd.DataFrame(internships)
