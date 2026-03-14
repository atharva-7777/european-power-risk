# -------------------------------------------------------------------
# generate_narrative()
# Narrative summarising gas fundamentals, carbon market signals, power pricing implications, and fuel-switch dynamics.
# This replaces manual analyst write-ups with an automated brief.
# -------------------------------------------------------------------

def generate_narrative(df):

    latest = df.iloc[-1]

    gas         = round(latest["ttf_gas"], 2)
    carbon      = round(latest["carbon"], 2)
    storage     = round(latest["storage_pct"], 1)
    storage_dev = round(latest["storage_deviation"], 1)
    power       = round(latest["power_price"], 2)
    spark       = round(latest["spark_spread"], 2)
    dark        = round(latest["dark_spread"], 2)
    fuel        = round(latest["fuel_switch"], 2)
    gas_mom     = round(latest["gas_momentum"], 2)
    carbon_mom  = round(latest["carbon_momentum"], 2)

    storage_signal = "tightness" if storage_dev < 0 else "comfortable supply"
    spark_signal   = "tight generation margins" if spark < 5 else "healthy margins"
    fuel_signal    = (
        "Coal generation is currently more economical than gas at the margin, "
        "suppressing gas demand for power."
        if fuel < 0 else
        "Gas generation remains competitive relative to coal at current prices."
    )
    gas_trend    = "bullish" if gas_mom > 0 else "bearish"
    carbon_trend = "rising"  if carbon_mom > 0 else "softening"
    carbon_cost  = round(carbon * 0.35, 2)

    narrative = f"""
Gas Fundamentals:
TTF gas is currently trading at {gas} EUR/MWh. EU gas storage stands at {storage}%, \
which is {storage_dev} ppt relative to the seasonal average. Storage levels indicate \
{storage_signal} in the gas market. Gas momentum (MA5 - MA20) of {gas_mom} EUR/MWh \
confirms a {gas_trend} near-term trend.

Carbon Market:
EU carbon prices are trading at {carbon} EUR/t, contributing approximately \
{carbon_cost} EUR/MWh to the CCGT marginal cost stack at a 0.35 tCO2/MWh emission \
factor. Carbon momentum of {carbon_mom} signals a {carbon_trend} cost floor for \
power generation.

Power Market Implications:
German day-ahead power prices are approximately {power} EUR/MWh. The clean spark \
spread is {spark} EUR/MWh, indicating {spark_signal} for gas-fired power plants. \
The clean dark spread is {dark} EUR/MWh.

Fuel Switching Signal:
The fuel switching signal is {fuel} EUR/MWh. {fuel_signal}

Risk Outlook:
Gas storage trajectory and carbon price momentum remain the key drivers of European \
power price risk. \
{'The storage deficit of ' + str(abs(storage_dev)) + ' ppt below seasonal norms is the primary structural upside risk for TTF and power in the near term.' if storage_dev < -5 else 'Storage is broadly in line with seasonal norms.'}
"""

    return narrative