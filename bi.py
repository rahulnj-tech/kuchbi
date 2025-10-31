import streamlit as st
import feedparser
from datetime import datetime, timedelta

# ----------- F&O Stocks List (NSE) -----------
fno_stocks = [
    "RELIANCE", "TCS", "INFY", "HDFCBANK", "ICICIBANK", "SBIN", "AXISBANK",
    "LT", "HINDUNILVR", "KOTAKBANK", "HCLTECH", "MARUTI", "ITC", "BAJFINANCE",
    "WIPRO", "ADANIENT", "ADANIPORTS", "TATAMOTORS", "ULTRACEMCO", "POWERGRID",
    "NTPC", "INDUSINDBK", "ASIANPAINT", "TITAN", "M&M", "BRITANNIA", "HEROMOTOCO",
    "ONGC", "APOLLOHOSP", "EICHERMOT", "SUNPHARMA", "COALINDIA", "GRASIM",
    "HDFCLIFE", "CIPLA", "TECHM", "NESTLEIND", "HINDALCO", "BPCL", "JSWSTEEL",
    "DRREDDY", "DIVISLAB", "BAJAJFINSV", "BAJAJ-AUTO", "TATAPOWER", "TATACHEM"
]

# ----------- Function to get news -----------
def fetch_news(stock, days):
    query = f"{stock} stock india"
    rss_url = f"https://news.google.com/rss/search?q={query}"
    feed = feedparser.parse(rss_url)
    
    cutoff_date = datetime.now() - timedelta(days=days)
    news_list = []

    for entry in feed.entries:
        if hasattr(entry, "published"):
            pub_date = datetime(*entry.published_parsed[:6])
            if pub_date >= cutoff_date:
                news_list.append({
                    "title": entry.title,
                    "link": entry.link,
                    "date": pub_date.strftime("%Y-%m-%d")
                })
    return news_list

# ----------- Streamlit UI -----------
st.title("📈 F&O Stock News — Google API RSS")

# Stock selection
stock = st.selectbox("Select F&O Stock", fno_stocks)

# Duration filter
period = st.radio("Select Period", ["1 Week", "1 Month", "3 Months", "6 Months"])

period_days = {
    "1 Week": 7,
    "1 Month": 30,
    "3 Months": 90,
    "6 Months": 180
}[period]

st.write(f"🔍 Showing news for **{stock}** for **{period}**")

# Fetch & display
news_data = fetch_news(stock, period_days)

if news_data:
    for news in news_data:
        st.write(f"### 📰 {news['title']}")
        st.write(f"[🔗 Read link]({news['link']})")
        st.caption(f"📅 {news['date']}")
        st.markdown("---")
else:
    st.warning("No news found for this period.")
