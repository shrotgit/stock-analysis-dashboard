# Stock Analysis Dashboard

A full-stack web application built with **Flask**, **scikit-learn**, **yfinance**, and **Chart.js** for technical stock analysis, historical strategy backtesting, and next-day directional price prediction using a Random Forest classifier.

## Features

- **Live Market Data**: Fetches 5 years of historical daily price data for any Yahoo Finance ticker (e.g., `RELIANCE.NS`, `TCS.NS`, `AAPL`).
- **Technical Indicators**:
  - **20-day & 50-day Moving Average (MA) Crossover** (`BUY` / `SELL` momentum signals)
  - **14-day Relative Strength Index (RSI)** for overbought/oversold detection
- **Machine Learning Prediction**:
  - Trains a `RandomForestClassifier` (100 trees) on engineered features (`Daily_Return`, `MA_20 / MA_50` ratio, and `RSI_14`) using a chronological 80/20 train-test split to avoid look-ahead bias.
  - Predicts next-day directional movement (`Up` / `Down`) alongside out-of-sample test accuracy.
- **Historical Strategy Backtest**:
  - Simulates an MA-crossover trading strategy starting with ₹1,00,000 capital and benchmarks strategy returns directly against Buy & Hold performance.
- **Interactive Dashboard**:
  - Dark-themed responsive UI with live metric cards and an interactive 5-year Chart.js plot of Close Price, MA 20, and MA 50.

## Tech Stack

- **Backend**: Python, Flask
- **Data & ML**: `yfinance`, `pandas`, `numpy`, `scikit-learn`
- **Frontend**: HTML5, CSS3, JavaScript (Fetch API), Chart.js

## Project Structure

```text
stock-analysis-dashboard/
├── app.py                  # Flask server, feature engineering, ML model, and backtester
├── templates/
│   └── index.html          # Frontend dashboard UI and Chart.js visualization
├── requirements.txt        # Python dependencies
├── .gitignore
└── README.md
```

## Getting Started

1. **Clone the repository**
   ```bash
   git clone https://github.com/shrotgit/stock-analysis-dashboard.git
   cd stock-analysis-dashboard
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. Open your browser and navigate to `http://127.0.0.1:5000`, enter a stock ticker (e.g., `RELIANCE.NS`), and click **Analyse**.

## Disclaimer

This project is for educational and analytical purposes only and does not constitute financial or investment advice.
