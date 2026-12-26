import os

import requests

query = input("What type of news are you interested in today? ")

api_key = os.getenv("NEWS_API_KEY")
if not api_key:
	raise RuntimeError("Set the NEWS_API_KEY environment variable before running this app.")

r = requests.get(
	"https://newsapi.org/v2/everything",
	params={"q": query, "from": "2026-10-13", "sortBy": "publishedAt", "apiKey": api_key},
)

data = r.json()

articles = data["articles"]

