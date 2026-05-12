import requests
from bs4 import BeautifulSoup

def scrape_page(url: str):
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers, timeout=10)

    soup = BeautifulSoup(response.text, "html.parser")

    paragraphs = soup.find_all("p")

    text = "\n".join([p.get_text() for p in paragraphs])

    return text
