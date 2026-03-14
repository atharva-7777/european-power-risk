import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime

# -------------------------------------------------------------------
# fetch_gas()
# Retrieves historical TTF natural gas futures prices from Yahoo Finance.
# TTF is the primary gas benchmark used in European energy markets.
# -------------------------------------------------------------------
def fetch_gas(days=120):

    ticker = yf.Ticker("TTF=F")

    df = ticker.history(period=f"{days}d")

    df = df[["Close"]].reset_index()
    df.columns = ["date", "ttf_gas"]

    df["date"] = pd.to_datetime(df["date"]).dt.tz_localize(None).dt.normalize()

    df = df.dropna().sort_values("date")

    return df

# -------------------------------------------------------------------
# fetch_carbon()
# Retrieves EU carbon allowance (EUA) prices from Yahoo Finance.
# Carbon prices represent the emissions cost embedded in power generation.
# -------------------------------------------------------------------
def fetch_carbon(days=120):

    ticker = yf.Ticker("CO2.L")

    df = ticker.history(period=f"{days}d")

    df = df[["Close"]].reset_index()
    df.columns = ["date", "carbon"]

    df["date"] = pd.to_datetime(df["date"]).dt.tz_localize(None).dt.normalize()

    df = df.dropna().sort_values("date")

    return df

# -------------------------------------------------------------------
# fetch_storage()
# Generates a synthetic EU gas storage trajectory to approximate seasonal drawdown behaviour.
# Storage data is simulated because direct API access to GIE AGSI data is restricted in this prototype.
# -------------------------------------------------------------------
def fetch_storage(days=120):

    dates = pd.date_range(end=datetime.today(), periods=days, freq="D")
    base = 80
    trend = np.linspace(0, -20, days)
    noise = np.random.normal(0, 0.4, days)

    storage = base + trend + noise

    df = pd.DataFrame({
        "date": dates,
        "storage_pct": storage
    })

    df["date"] = pd.to_datetime(df["date"]).dt.normalize()

    return df

# -------------------------------------------------------------------
# fetch_power()
# Derives a simplified German day-ahead power price.
# Power price is marginal gas generation cost stack (gas price × heat rate + carbon price × emission factor) with a small noise component.
# -------------------------------------------------------------------
def fetch_power(gas_df, carbon_df):

    df = gas_df.merge(carbon_df, on="date", how="inner")

    heat_rate = 1.8
    emission_factor = 0.35

    noise = np.random.normal(0, 2, len(df))

    df["power_price"] = (df["ttf_gas"] * heat_rate + df["carbon"] * emission_factor + noise)

    return df[["date", "power_price"]]