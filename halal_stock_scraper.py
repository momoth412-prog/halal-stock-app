# halal_stock_scraper.py

import yfinance as yf
import pandas as pd

stocks = ["AAPL", "MSFT", "GOOGL", "AMZN", "TSLA", "NVDA", "BABA", "INTC", "AMD", "NFLX"]

halal_blacklist = ["Alcohol", "Tobacco", "Gambling", "Pork", "Interest", "Military", "Weapons"]

data_list = []
for ticker in stocks:
    stock = yf.Ticker(ticker)
    info = stock.info

    name = info.get("longName", ticker)
    sector = info.get("sector", "Unknown")
    pe_ratio = info.get("trailingPE", None)
    debt_to_equity = info.get("debtToEquity", None)
    revenue_growth = info.get("revenueGrowth", None)

    halal_score = "Halal"
    for word in halal_blacklist:
        if sector and word.lower() in sector.lower():
            halal_score = "Not Halal"
            break

    data_list.append({
        "Ticker": ticker,
        "Name": name,
        "Sector": sector,
        "P/E Ratio": pe_ratio,
        "Debt/Equity": debt_to_equity,
        "Revenue Growth": revenue_growth,
        "Halal": halal_score
    })

df = pd.DataFrame(data_list)
df.to_csv("halal_stock_list.csv", index=False)

print("Halal stock CSV generated: halal_stock_list.csv")
streamlit
yfinance
pandas
