import os

import requests
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

from send_email import send_email

load_dotenv()

# Stop early with a clear message if a setting is missing
for name in ["GOOGLE_API_KEY", "NEWS_API_KEY", "EMAIL_ADDRESS", "EMAIL_APP_PASSWORD"]:
    if not os.getenv(name):
        raise SystemExit(f"{name} is missing. Add it to the .env file.")

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
NEWS_API_KEY = os.getenv("NEWS_API_KEY")

# Make request
url = "https://newsapi.org/v2/top-headlines"
params = {"category": "business", "language": "en", "pageSize": 8,
          "apiKey": NEWS_API_KEY}
response = requests.get(url, params=params, timeout=10)

# Get a dictionary with data
content = response.json()
if content.get("status") != "ok":
    raise SystemExit(f"Could not get the news: {content.get('message')}")

articles = content["articles"]
if not articles:
    raise SystemExit("No news articles found.")

# Keep only the parts the AI needs
news = ""
for article in articles:
    news = news + f"- {article['title']}: {article['description']}\n"
print(news)

# AI summarizing the news
model = init_chat_model(
    model="gemini-3.8-flash",
    model_provider="google_genai",
    api_key=GOOGLE_API_KEY
)

prompt = f"""
You're a news summarizer.
Write a short paragraph analyzing those news.
Add another second paragraph to tell me
how they affect the stock market.
Here are the news articles:
{news}
"""
summary = model.invoke(prompt).text
print(summary)

send_email(subject="News Summary", body=summary)
print("Email sent.")
