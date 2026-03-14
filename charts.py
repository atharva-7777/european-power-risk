import matplotlib.pyplot as plt

# -------------------------------------------------------------------
# chart_gas_carbon()
# Plots the relationship between TTF gas prices and EUA carbon prices.
# These are the two main marginal cost drivers of European power prices.
# -------------------------------------------------------------------
def chart_gas_carbon(df):

    plt.figure(figsize=(10,5))

    plt.plot(df["date"], df["ttf_gas"], label="TTF Gas")
    plt.plot(df["date"], df["carbon"], label="Carbon (EUA)")

    plt.title("Gas vs Carbon Price Trend")
    plt.xlabel("Date")
    plt.ylabel("Price")

    plt.legend()

    plt.tight_layout()

    plt.savefig("charts/gas_carbon_trend.png")

    plt.close()

# -------------------------------------------------------------------
# chart_storage()
# Visualises EU gas storage levels compared with a seasonal benchmark.
# The deviation from seasonal levels is used as a signal for market tightness or supply surplus in the gas market.
# -------------------------------------------------------------------
def chart_storage(df):

    plt.figure(figsize=(10,5))

    plt.plot(df["date"], df["storage_pct"], label="Storage %")
    plt.plot(df["date"], df["storage_seasonal"], label="Seasonal Avg")

    plt.title("EU Gas Storage vs Seasonal Average")
    plt.xlabel("Date")
    plt.ylabel("Storage Level (%)")

    plt.legend()

    plt.tight_layout()

    plt.savefig("charts/storage_tightness.png")

    plt.close()

# -------------------------------------------------------------------
# chart_spark_spread()
# Compares gas-fired (spark) and coal-fired (dark) generation margins.
# This helps identify fuel-switch dynamics between gas and coal.
# -------------------------------------------------------------------
def chart_spark_spread(df):

    plt.figure(figsize=(10,5))

    plt.plot(df["date"], df["spark_spread"], label="Spark Spread")
    plt.plot(df["date"], df["dark_spread"], label="Dark Spread")

    plt.title("Spark vs Dark Spread")
    plt.xlabel("Date")
    plt.ylabel("Spread")

    plt.legend()

    plt.tight_layout()

    plt.savefig("charts/spread_signal.png")

    plt.close()