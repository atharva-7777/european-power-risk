# European Cross-Commodity Risk Pack

**Gas + Carbon → Power Curve Implications**

Author: Atharva Natani
Email: atharvanatani2004@gmail.com

---

# Project Overview

This project builds a small automated monitor that converts **European gas and carbon fundamentals into a daily trading narrative for the power market**.

The pipeline pulls public market data, calculates cross-commodity metrics used by power traders, generates charts, and automatically produces a short desk brief summarising the current market situation.

The objective is to replicate a simple **daily analyst workflow used on a European power trading desk**.

Running the script (`python main.py` to regenerate all outputs.) generates:

* Clean market dataset
* Daily monitoring metrics
* Charts showing cross-commodity relationships
* A short narrative brief summarising the market

---

# Running the Project

### Install dependencies

```
pip install -r requirements.txt
```

### Run the full pipeline

```
python main.py
```

After running the script, the following outputs are generated automatically.

---

# Output Files

```
outputs/
    market_data.csv
    market_metrics.csv
    daily_brief.txt

charts/
    gas_carbon_trend.png
    storage_tightness.png
    spread_signal.png
```

**market_data.csv**

Merged dataset containing:

* TTF gas price
* EUA carbon price
* EU gas storage level
* Derived power price

**market_metrics.csv**

Dataset enriched with calculated monitoring metrics.

**daily_brief.txt**

Automatically generated market summary based on the latest metrics.

---

# Monitoring Metrics

The monitor tracks several cross-commodity indicators that directly influence European power prices.

| Metric                            | Interpretation                                            |
| --------------------------------- | --------------------------------------------------------- |
| **TTF Gas Price**                 | Primary marginal fuel cost for gas-fired power generation |
| **EUA Carbon Price**              | Emissions cost embedded in the power stack                |
| **Storage Deviation vs Seasonal** | Indicator of gas supply tightness                         |
| **Gas Momentum (MA5 − MA20)**     | Short-term gas trend                                      |
| **Carbon Momentum (MA5 − MA20)**  | Direction of the carbon cost floor                        |
| **Clean Spark Spread**            | Profitability of gas-fired power plants                   |
| **Clean Dark Spread**             | Profitability of coal-fired plants                        |
| **Fuel Switching Signal**         | Indicates whether gas or coal is economically preferred   |

These metrics are computed automatically in **metrics.py**.

---

# Charts

Three charts are generated automatically:

**Gas vs Carbon Trend**

Shows the two main cost drivers of European power prices.

**EU Gas Storage vs Seasonal Average**

Shows whether storage levels are above or below seasonal norms, which is an important signal for gas market tightness.

**Spark vs Dark Spread**

Shows the relative profitability of gas-fired vs coal-fired generation and highlights potential fuel-switching behaviour.

---

# Narrative Generation

The file **ai_summary.py** generates the daily brief automatically.

The script extracts the latest metric values and builds a short structured narrative covering:

* Gas market fundamentals
* Carbon market signal
* Power market implications
* Fuel switching dynamics
* Near-term risk outlook

The goal is to reduce manual analyst reporting time by automatically converting structured metrics into a readable desk summary.

**The current implementation is rule-based but the workflow is designed so it could easily be extended with an LLM API (e.g. OpenAI or Claude) to generate more flexible narratives.**

---

# Data Sources

| Series         | Source                               |
| -------------- | ------------------------------------ |
| TTF Gas        | Yahoo Finance (`TTF=F`)              |
| EUA Carbon     | Yahoo Finance (`CO2.L`)              |
| EU Gas Storage | Simulated seasonal trajectory        |
| Power Price    | Derived from gas + carbon cost stack |

---

# Notes on Data

**EU storage data and power prices are generated using simplified models because direct APIs for these series are not easily accessible in a free environment.**

Storage follows a typical winter drawdown pattern, while power price is approximated using the gas + carbon marginal cost stack.

These assumptions allow the monitoring system to demonstrate the workflow without relying on restricted data sources.

---

# Case Study Deliverables

This repository contains all components requested in the case study:

* Desk note (1–3 pages)
* Automated Python workflow
* Daily monitoring metrics
* Generated charts
* Automated narrative brief
* Reproducible environment (requirements.txt)

All outputs can be regenerated by running **main.py**.
