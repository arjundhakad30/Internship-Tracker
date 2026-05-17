import pandas as pd

def scrape_linkedin(domain):
    data = [
        {
            "title": f"{domain.title()} Intern",
            "company": "Sample Company",
            "paid": "Paid",
            "email": "",
            "link": "https://linkedin.com/jobs",
            "source": "LinkedIn",
            "domain": domain
        }
    ]
    return pd.DataFrame(data)
