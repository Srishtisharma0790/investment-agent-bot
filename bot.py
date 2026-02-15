import requests
from twilio.rest import Client
from datetime import datetime
import pytz

# ========== CONFIG ==========

TWILIO_SID = "YOUR_TWILIO_SID"
TWILIO_AUTH = "YOUR_TWILIO_AUTH_TOKEN"
FROM_WHATSAPP = "whatsapp:+14155238886"
TO_WHATSAPP = "whatsapp:+YOUR_PHONE"

CRYPTOPANIC_KEY = "YOUR_CRYPTOPANIC_API_KEY"

TIMEZONE = "Asia/Jakarta"

# ============================

def get_btc_price():
    url = "https://api.coingecko.com/api/v3/simple/price"
    params = {
        "ids": "bitcoin",
        "vs_currencies": "usd",
        "include_24hr_change": "true"
    }
    data = requests.get(url, params=params).json()
    return data["bitcoin"]["usd"], data["bitcoin"]["usd_24h_change"]

def get_crypto_news():
    url = f"https://cryptopanic.com/api/v1/posts/?auth_token={CRYPTOPANIC_KEY}&currencies=BTC&public=true"
    data = requests.get(url).json()
    headlines = [x["title"] for x in data["results"][:3]]
    return headlines

def analyze_sentiment(change):
    if change > 2:
        return "Strongly Bullish 🚀"
    elif change > 0.5:
        return "Bullish 📈"
    elif change < -2:
        return "Strongly Bearish 🔻"
    elif change < -0.5:
        return "Bearish 📉"
    else:
        return "Neutral ⚖️"

def send_whatsapp_message(body):
    client = Client(TWILIO_SID, TWILIO_AUTH)
    client.messages.create(
        body=body,
        from_=FROM_WHATSAPP,
        to=TO_WHATSAPP
    )

def run_agent():
    price, change = get_btc_price()
    news = get_crypto_news()
    sentiment = analyze_sentiment(change)

    now = datetime.now(pytz.timezone(TIMEZONE)).strftime("%I:%M %p")

    msg = f"""📊 *Bitcoin Update — {now} WIB*

💰 Price: ${price:,.2f}
📈 24h Change: {change:.2f}%
🧠 Sentiment: {sentiment}

📰 *Top News:*
• {news[0]}
• {news[1]}
• {news[2]}
"""

    send_whatsapp_message(msg)

if __name__ == "__main__":
    run_agent()
