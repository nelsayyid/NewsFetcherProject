# fetcher.py
#
# This version fetches live news from the WNBA website by downloading
# the page HTML and extracting article titles, links, etc.
#

import requests
from bs4 import BeautifulSoup
from typing import List, Dict
from db import upsert_posts

WNBA_NEWS_URL = "https://www.wnba.com/news"

def fetch_posts() -> List[Dict]:
    """
    Fetches news articles from the WNBA news page by scraping HTML.
    Since WNBA does not offer a public API, we load the webpage
    and parse out article titles, links, and summaries.
    """

    # Download page HTML
    response = requests.get(WNBA_NEWS_URL, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # Each WNBA article is usually in an <article> tag.
    # This selector may change if the website layout changes.
    articles = soup.select("article")

    results = []
    counter = 1

    for article in articles:
        # Extract title
        title_tag = article.select_one("h3, h2, a")
        title = title_tag.get_text(strip=True) if title_tag else "No Title Found"

        # Extract summary/description if available
        summary_tag = article.select_one("p")
        summary = summary_tag.get_text(strip=True) if summary_tag else ""

        # Extract link
        link_tag = article.select_one("a")
        link = link_tag.get("href") if link_tag else ""

        # Make link absolute if needed
        if link and link.startswith("/"):
            link = "https://www.wnba.com" + link

        results.append({
            "id": counter,          # manually generated ID
            "userId": 1,            # arbitrary field to keep DB structure consistent
            "title": title,
            "body": f"{summary}\n{link}"
        })

        counter += 1

    return results


def sync_posts():
    """
    Fetches and writes scraped articles to SQLite.
    Returns the number of articles saved.
    """
    posts = fetch_posts()
    upsert_posts(posts)
    return len(posts)


if __name__ == "__main__":
    print(f"Synced {sync_posts()} posts")
