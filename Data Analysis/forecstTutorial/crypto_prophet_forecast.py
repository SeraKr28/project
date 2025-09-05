"""
All-in-one crypto analysis + Prophet forecasting demo with an extra (dummy) sentiment regressor.

What you get:
1) Fetch BTC & ETH historical prices from CoinGecko (no key needed)
2) Engineer features (returns, volatility, moving averages)
3) Fit Prophet with an extra regressor called `sentiment`
4) Forecast 30 days ahead and plot interactive forecast + components
5) (Optional) Load your own daily sentiment CSV and use that instead of dummy data

How to run (Python 3.10+ recommended):
-------------------------------------------------
pip install pandas numpy requests prophet plotly python-dateutil
python "Crypto Prophet + Sentiment (All-in-One).py"

Notes:
- Prophet may install cmdstan on first run; it can take a few minutes.
- CoinGecko rate limits—don’t hammer the API. Days=365 by default below.
- If you provide your own sentiment file, it must have columns: ds (YYYY-MM-DD) and sentiment (numeric).
"""
from __future__ import annotations

import os
import sys
import json
import math
import time
import random
from dataclasses import dataclass
from typing import Optional, Tuple

import numpy as np
import pandas as pd
import requests
from dateutil import tz

# Prophet
from prophet import Prophet
from prophet.plot import plot_plotly, plot_components_plotly

# Plotly
import plotly.io as pio

# -------------------------------------------------
# Config
# -------------------------------------------------
VS_CURRENCY = "usd"
DAYS = 365  # 1 year
FORECAST_DAYS = 30
USE_USER_SENTIMENT = False  # set True and provide SENTIMENT_CSV to use your own sentiment
SENTIMENT_CSV = "sentiment_daily.csv"  # optional CSV with columns: ds, sentiment

# -------------------------------------------------
# Helpers
# -------------------------------------------------
COINGECKO_BASE = "https://api.coingecko.com/api/v3"

@dataclass
class MarketData:
    coin_id: str
    df: pd.DataFrame  # index=timestamp, columns: price, volume (if available)


def fetch_coingecko_market_chart(coin_id: str, vs_currency: str = VS_CURRENCY, days: int | str = DAYS) -> MarketData:
    """Fetch historical market data from CoinGecko for a given coin.

    Returns a DataFrame indexed by UTC timestamp with columns: price, volume, market_cap (if available)
    """
    url = f"{COINGECKO_BASE}/coins/{coin_id}/market_chart"
    params = {"vs_currency": vs_currency, "days": str(days)}
    r = requests.get(url, params=params, timeout=30)
    r.raise_for_status()
    data = r.json()

    def to_df(arr, col):
        if not arr:
            return pd.DataFrame(columns=[col])
        df = pd.DataFrame(arr, columns=["timestamp", col])
        df["timestamp"] = pd.to_datetime(df["timestamp"], unit="ms", utc=True)
        df.set_index("timestamp", inplace=True)
        return df

    prices = to_df(data.get("prices", []), "price")
    mcap = to_df(data.get("market_caps", []), "market_cap")
    vols = to_df(data.get("total_volumes", []), "volume")

    df = prices.join([mcap, vols], how="outer").sort_index()
    df = df.asfreq("D").interpolate(limit_direction="both")  # daily frequency, interpolate gaps

    return MarketData(coin_id=coin_id, df=df)


def engineer_features(price_df: pd.DataFrame) -> pd.DataFrame:
    df = price_df.copy()
    df["returns"] = df["price"].pct_change()
    df["volatility_20"] = df["returns"].rolling(20).std()
    df["sma_20"] = df["price"].rolling(20).mean()
    df["sma_50"] = df["price"].rolling(50).mean()
    df["ema_20"] = df["price"].ewm(span=20, adjust=False).mean()
    df["ema_50"] = df["price"].ewm(span=50, adjust=False).mean()
    return df


def detect_crossovers(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    cond_up = (out["sma_20"] > out["sma_50"]) & (out["sma_20"].shift(1) <= out["sma_50"].shift(1))
    cond_dn = (out["sma_20"] < out["sma_50"]) & (out["sma_20"].shift(1) >= out["sma_50"].shift(1))
    out["golden_cross"] = cond_up
    out["death_cross"] = cond_dn
    return out


def load_or_create_sentiment(index: pd.DatetimeIndex, use_user_sentiment: bool = USE_USER_SENTIMENT, path: str = SENTIMENT_CSV) -> pd.Series:
    """Return a daily sentiment series aligned to the given index.

    If use_user_sentiment=True and CSV available, use that; otherwise make a dummy sentiment in [-1,0,1].
    """
    if use_user_sentiment and os.path.exists(path):
        s = pd.read_csv(path, parse_dates=["ds"])  # columns: ds, sentiment
        s = s.set_index("ds")["sentiment"].asfreq("D").interpolate(limit_direction="both")
        # align to index
        s = s.reindex(index).fillna(method="ffill").fillna(0.0)
        return s
    # Dummy: smoothed random walk clipped to [-1, 1]
    rng = np.random.default_rng(42)
    vals = rng.normal(0, 0.3, size=len(index)).cumsum()
    vals = (vals - np.mean(vals)) / (np.std(vals) + 1e-9)
    vals = np.clip(vals, -1.0, 1.0)
    return pd.Series(vals, index=index, name="sentiment")


def build_prophet_dataframe(df: pd.DataFrame, sentiment: pd.Series) -> pd.DataFrame:
    x = df.copy()
    x = x.dropna(subset=["price"])  # ensure no NaNs in y
    x = x.join(sentiment.rename("sentiment"), how="left")
    x["sentiment"] = x["sentiment"].fillna(0.0)
    x = x.reset_index().rename(columns={"timestamp": "ds", "price": "y"})
    x["ds"] = x["ds"].dt.tz_localize(None)  # remove timezone
    # keep only required columns for Prophet + regressors
    return x[["ds", "y", "sentiment"]]


def fit_prophet_with_sentiment(train_df: pd.DataFrame) -> Prophet:
    m = Prophet(daily_seasonality=True, weekly_seasonality=True, yearly_seasonality=False)
    m.add_regressor("sentiment")
    m.fit(train_df)
    return m


def make_future_with_sentiment(model: Prophet, history: pd.DataFrame, extra_days: int, future_sentiment: Optional[pd.Series] = None) -> pd.DataFrame:
    future = model.make_future_dataframe(periods=extra_days, freq="D")
    future["ds"] = future["ds"].dt.tz_localize(None)  # remove timezone
    # Build full sentiment aligned to future index
    hist_sent = history.set_index("ds")["sentiment"]
    idx = future["ds"]
    if future_sentiment is None:
        # default: extend last known sentiment as 0.0 beyond history
        base = hist_sent.reindex(idx).fillna(method="ffill").fillna(0.0)
    else:
        fut_s = future_sentiment.reindex(idx)
        base = fut_s.fillna(method="ffill").fillna(0.0)
    future["sentiment"] = base.values
    return future


def main():
    print("Fetching BTC & ETH daily data from CoinGecko…")
    btc = fetch_coingecko_market_chart("bitcoin", VS_CURRENCY, DAYS)
    eth = fetch_coingecko_market_chart("ethereum", VS_CURRENCY, DAYS)

    # Engineer features for BTC and detect crossovers (FYI)
    btc_df = engineer_features(btc.df)
    btc_df = detect_crossovers(btc_df)

    # Simple correlation with ETH returns
    corr = btc_df["returns"].corr(engineer_features(eth.df)["returns"])
    print(f"BTC↔ETH returns correlation (last {DAYS} days): {corr:.3f}")

    # Build sentiment series
    sentiment = load_or_create_sentiment(btc_df.index, USE_USER_SENTIMENT, SENTIMENT_CSV)

    # Prepare Prophet dataframe
    train_df = build_prophet_dataframe(btc_df, sentiment)

    # Fit model
    print("Fitting Prophet with sentiment regressor… (first run may take a bit)")
    model = fit_prophet_with_sentiment(train_df)

    # Future sentiment (here: keep last known levels)
    future = make_future_with_sentiment(model, train_df, FORECAST_DAYS)

    # Forecast
    forecast = model.predict(future)

    # Save results
    out_dir = "./outputs"
    os.makedirs(out_dir, exist_ok=True)
    forecast_path = os.path.join(out_dir, "btc_prophet_forecast.parquet")
    forecast.to_parquet(forecast_path, index=False)
    print(f"Saved forecast to {forecast_path}")

    # Plot interactive forecast
    print("Opening interactive forecast figure…")
    fig = plot_plotly(model, forecast)
    # Save HTML so you can open it in a browser
    html_path = os.path.join(out_dir, "btc_prophet_forecast.html")
    pio.write_html(fig, file=html_path, auto_open=False, include_plotlyjs="cdn")
    print(f"Saved interactive forecast to {html_path}")

    # Components plot (trend/weekly)
    comp_fig = plot_components_plotly(model, forecast)
    comp_html_path = os.path.join(out_dir, "btc_prophet_components.html")
    pio.write_html(comp_fig, file=comp_html_path, auto_open=False, include_plotlyjs="cdn")
    print(f"Saved components plot to {comp_html_path}")

    # Print recent crossover signals for reference
    crosses = btc_df.loc[btc_df["golden_cross"] | btc_df["death_cross"], ["sma_20", "sma_50"]]
    print("\nRecent SMA(20/50) crossovers:")
    print(crosses.tail(10))

    print("\nDone. Open the saved HTML files in ./outputs to view the interactive charts.")


if __name__ == "__main__":
    main()
