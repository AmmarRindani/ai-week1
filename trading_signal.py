import os
from dotenv import load_dotenv
from groq import Groq
from newsapi import NewsApiClient

load_dotenv()
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))
newsapi_client = NewsApiClient(api_key=os.getenv("NEWSAPI_KEY"))

def fetch_headlines(topic):
    response = newsapi_client.get_everything(
        q=topic,
        language="en",
        sort_by="publishedAt",
        page_size=10
    )
    articles = response["articles"]
    headlines = [article["title"] for article in articles]
    return headlines

def format_headlines(headlines):
    return "\n".join([f"- {h}" for h in headlines])

def get_trading_signal(headlines):
    prompt = f"""You are an experienced stock market analyst specialising in BSE listed companies.

A trader is actively trading in the realestate and defence sectors on the BSE.

Here are today's latest news headlines relevant to these sectors:
{format_headlines(headlines)}

Based on these headlines analyse the overall market sentiment and give:
1. Signal: Either BULL or BEAR (one word, in caps)
2. Confidence: High, Medium, or Low
3. Reasoning: 3 bullet points explaining why, based on the headlines
4. One specific thing to watch in the realestate or defence sector today

Be direct. Think like a trader not a journalist."""

    response = groq_client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content

print("Fetching headlines...\n")

realestate_headlines = fetch_headlines("Indian real estate stocks DLF Godrej Properties")
defence_headlines = fetch_headlines("India defence stocks HAL BEL Mazagon")

all_headlines = realestate_headlines + defence_headlines
all_headlines = all_headlines[:15]

print(f"Found {len(all_headlines)} headlines\n")
print("=== TODAY'S HEADLINES ===\n")
print(format_headlines(all_headlines))
print("\n=== TRADING SIGNAL ===\n")

signal = get_trading_signal(all_headlines)
print(signal)