import os
from data_fetch import fetch_gas, fetch_carbon, fetch_storage, fetch_power
from metrics import calculate_metrics
from charts import chart_gas_carbon, chart_storage, chart_spark_spread
from ai_summary import generate_narrative

def main():

    os.makedirs("outputs", exist_ok=True)
    os.makedirs("charts",  exist_ok=True)

    gas     = fetch_gas()
    carbon  = fetch_carbon()
    power   = fetch_power(gas, carbon)
    storage = fetch_storage()

    df = gas.merge(carbon,  on="date", how="left")
    df = df.merge(storage,  on="date", how="left")
    df = df.merge(power,    on="date", how="left")

    df = df.sort_values("date")
    df = df.dropna()
    df = df.tail(90)

    df.to_csv("outputs/market_data.csv", index=False)

    df = calculate_metrics(df)

    df.to_csv("outputs/market_metrics.csv", index=False)

    chart_gas_carbon(df)
    chart_storage(df)
    chart_spark_spread(df)

    narrative = generate_narrative(df)

    print(narrative)

    with open("outputs/daily_brief.txt", "w") as f:
        f.write(narrative)

    print("Pipeline complete. Outputs saved to outputs/ and charts/")

if __name__ == "__main__":
    main()