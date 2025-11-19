import requests
from bs4 import BeautifulSoup

# This script scrapes the WNBA news page
# and prints the latest article titles from the site.

# URL of the WNBA news site
url = "https://www.wnba.com/news"

# Step 1: Send an HTTP request to fetch the webpage
response = requests.get(url)

# Check if the request was successful
if response.status_code == 200:
    print("Successfully connected to the WNBA website!\n")

    # Step 2: Parse the HTML using BeautifulSoup
    soup = BeautifulSoup(response.text, "html.parser")

    # Step 3: Look for articles
    # The WNBA site uses <h3> tags for article titles as of 2025
    article_titles = soup.find_all("h3")

    if len(article_titles) > 0:
        print("Latest WNBA News Articles:\n")

        # Step 4: Loop through and print titles
        for idx, title in enumerate(article_titles[:10], start=1):
            print(f"{idx}. {title.get_text(strip=True)}")
    else:
        print("No articles found. The page structure may have changed.")
else:
    print(f"Failed to connect. Status code: {response.status_code}")
