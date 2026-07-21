# Ethiopia Financial Inclusion Forecast

Forecasting system for Ethiopia's digital financial transformation using time series methods.

## Overview

This project forecasts Ethiopia's financial inclusion indicators (Account Ownership and Digital Payment Usage) for 2025-2027, analyzing the impact of events like product launches, policy changes, and infrastructure investments.

**Key Metrics**:
- Account Ownership Rate (Access): % of adults with bank or mobile money account
- Mobile Money Account Penetration (Usage Proxy): % of adults with mobile money account

**Current Status**:
- Account Ownership: 49% (2024)
- Mobile Money Accounts: 9.45% (2024)
- NFIS-II 2025 Target: 70% (unlikely to be met)

## Project Structure

```
ethiopia-fi-forecast/
├── .github/workflows/       # CI/CD configuration
├── dashboard/
│   └── app.py               # Streamlit dashboard
├── data/
│   ├── raw/                  # Starter dataset
│   │   ├── ethiopia_fi_unified_data.csv
│   │   └── reference_codes.csv
│   └── processed/            # Analysis-ready data
├── notebooks/               # Analysis notebooks
├── src/                     # Source code
├── models/                  # Trained models
├── reports/                 # Analysis reports and figures
├── requirements.txt         # Python dependencies
└── README.md
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/saremworkuu/Forecasting-Financial-Inclusion-in-Ethiopia.git
cd ethiopia-fi-forecast
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Running the Dashboard

The interactive Streamlit dashboard provides visualizations of historical trends, forecasts, and policy insights.

**Start the dashboard**:
```bash
streamlit run dashboard/app.py
```

The dashboard will open in your browser at `http://localhost:8501`

**Dashboard Pages**:
- **Overview**: Key metrics, growth highlights, recent events
- **Trends**: Historical time series analysis (2014-2024)
- **Forecasts**: 2025-2027 projections with scenario analysis
- **Inclusion Projections**: Policy insights and target progress

### Running Analysis Notebooks

1. Launch Jupyter:
```bash
jupyter notebook
```

2. Open notebooks from the `notebooks/` directory:
- `task2_eda.ipynb`: Exploratory Data Analysis
- `task3_impact_modeling.ipynb`: Event Impact Modeling
- `task4_forecasting.ipynb`: Forecasting Models

### Data Processing Pipeline

Run the Task 1 pipeline to process raw data:
```bash
python src/task1_pipeline.py
```

This generates:
- `data/processed/ethiopia_fi_unified_data_enriched.csv`
- `data/processed/observations_events_targets.csv`
- `data/processed/impact_links.csv`

## Data Sources

- **Global Findex Database**: World Bank's financial inclusion survey
- **Operator Reports**: Telebirr, M-Pesa, EthSwitch
- **National Bank of Ethiopia**: Policy and regulatory data
- **Ethio Telecom**: Infrastructure data (4G coverage)

## Key Findings

### Account Ownership Growth Deceleration
- 2014-2017: +13pp (rapid expansion)
- 2017-2021: +11pp (continued growth)
- 2021-2024: +3pp (deceleration despite 65M+ MM accounts)

### Mobile Money Acceleration
- 2021: 4.7% (Telebirr launch year)
- 2024: 9.45% (doubled in 3 years)
- Forecast 2027: 24.9% (base scenario)

### P2P Digital Payments Surpass ATM
- P2P transactions grew 158% YoY
- ATM transactions grew 26% YoY
- Historic milestone: digital > cash for payments

### Persistent Gender Gap
- Women hold only 14% of mobile money accounts
- 18pp gender gap in account ownership
- Target: 50% female MM share by 2030

## Forecasts (2025-2027)

### Account Ownership
- **Base Scenario**: 53.5% (2025) → 60.8% (2027)
- **NFIS-II 2025 Target**: 70% (unlikely to be met)
- **Uncertainty**: ±4.5pp (95% CI)

### Mobile Money Accounts
- **Base Scenario**: 14.6% (2025) → 24.9% (2027)
- **Optimistic Scenario**: 32.5% (2027)
- **Uncertainty**: ±2.3pp (95% CI)

## Limitations

- **Sparse Data**: Only 5 Findex points over 13 years
- **Survey-Operator Disconnect**: 65M registered vs 9.45% survey-reported MM ownership
- **Event Uncertainty**: Future events (2025) are projections
- **Limited Disaggregation**: No urban-rural or regional breakdowns

## Team

- **Tutors**: Kerod, Mahbubah, Feven
- **Organization**: Selam Analytics

## License

This project is part of a financial inclusion forecasting challenge.
