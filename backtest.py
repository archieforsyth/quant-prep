import yfinance as yf
import pandas as pd

# 1. Import the data (needs internet)
prices = yf.download("^GSPC", start="2010-01-01", auto_adjust=True)["Close"].squeeze()
# downloads dataframe, isolates Close column (price at end of each trading day), converts from column table to list.
# Offline? Save any price file as prices.csv with Date and Close columns, then use:
# prices = pd.read_csv("prices.csv", index_col="Date", parse_dates=True)["Close"]

# 2. Daily returns
returns = prices.pct_change().dropna()
# gives percentage change from previous day, removes missing values (day 1).
#print(returns)

# 3. The rule: hold the index when it is above its 200-day average
signal = (prices > prices.rolling(200).mean()).astype(int)
# compares price to 200 day average, returns 1 to hold the index, 0 to stay out.
#print(signal)

# 4. Avoid look-ahead bias: trade on yesterday's signal, not today's
strategy_returns = returns * signal.shift(1).reindex(returns.index).fillna(0)
# Gives return on a hold day (based off previous day's data), 0 else.
#print(strategy_returns)

# 5. Compare results
def summarise(r):
    growth = (1 + r).cumprod()
    #multiplies daily growth factors, final value is cumulative growth factor. i.e. Investing £1 on day 1 becomes £growth.iloc[-1] on final day if left to grow.
    years = len(r) / 252
    cagr = growth.iloc[-1] ** (1 / years) - 1
    #compound annual growth rate, takes final total growth, takes geometric yearly average, minuses 1 to convert from a factor to a rate.
    vol = r.std() * (252 ** 0.5)
    drawdown = (growth / growth.cummax() - 1).min()
    return {"CAGR": cagr, "Volatility": vol, "Max drawdown": drawdown}

results = pd.DataFrame({
    "Buy and hold": summarise(returns),
    "200-day rule": summarise(strategy_returns),
})
print(results.round(3))

import matplotlib.pyplot as plt
(1 + returns).cumprod().plot(label="Buy and hold", legend=True)
(1 + strategy_returns).cumprod().plot(label="200-day rule", legend=True)
plt.show()
