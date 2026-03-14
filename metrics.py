import numpy as np

# -------------------------------------------------------------------
# calculate_metrics()
# Computes the core cross-commodity monitoring metrics used in the analysis.
# These include gas and carbon momentum indicators, storage tightness signals, generation spreads (spark and dark), and the fuel-switch signal between gas and coal.
# -------------------------------------------------------------------
def calculate_metrics(df):

    df["gas_ma5"]  = df["ttf_gas"].rolling(5).mean()
    df["gas_ma20"] = df["ttf_gas"].rolling(20).mean()

    df["carbon_ma5"]  = df["carbon"].rolling(5).mean()
    df["carbon_ma20"] = df["carbon"].rolling(20).mean()

    df["gas_momentum"]    = df["gas_ma5"]    - df["gas_ma20"]
    df["carbon_momentum"] = df["carbon_ma5"] - df["carbon_ma20"]

    df["storage_seasonal"]  = 60 + 20 * np.sin(2 * np.pi * df.index / 365)
    df["storage_deviation"] = df["storage_pct"] - df["storage_seasonal"]

    heat_rate = 1.8
    emission  = 0.35

    coal_cost     = 13
    coal_heat     = 2.6
    coal_emission = 0.85

    df["spark_spread"] = df["power_price"] - (df["ttf_gas"] * heat_rate) - (df["carbon"] * emission)
    df["dark_spread"]  = df["power_price"] - (coal_cost * coal_heat) - (df["carbon"] * coal_emission)
    df["fuel_switch"] = df["spark_spread"] - df["dark_spread"]

    return df