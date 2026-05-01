
import requests
from bs4 import BeautifulSoup

def scrape_website(url):
    headers = {"User-Agent": "Mozilla/5.0"}
    res = requests.get(url, headers=headers, timeout=10)
    soup = BeautifulSoup(res.text, "html.parser")

    texts = []
    for tag in soup.find_all(["h1", "h2", "p"]):
        texts.append(tag.get_text(strip=True))

    return texts
