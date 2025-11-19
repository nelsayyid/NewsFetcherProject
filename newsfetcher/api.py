from flask import Flask, jsonify
import requests
from bs4 import BeautifulSoup

app = Flask(__name__)

@app.route("/wnba-news", methods=["GET"])
def get_wnba_news():
    url = "https://www.wnba.com/news"
    response = requests.get(url)

    if response.status_code != 200:
        return jsonify({"error": "Failed to connect"}), response.status_code

    soup = BeautifulSoup(response.text, "html.parser")
    article_titles = soup.find_all("h3")

    news = [title.get_text(strip=True) for title in article_titles[:10]]

    if not news:
        return jsonify({"message": "No articles found"}), 200

    return jsonify({"articles": news}), 200

if __name__ == "__main__":
    app.run(debug=True)
