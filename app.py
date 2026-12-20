# -*- coding: utf-8 -*-
"""
Created on Tue Jul  7 18:26:29 2026

@author: shrot
"""

from flask import Flask, render_template, request, jsonify
import yfinance as yf
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

app = Flask(__name__)

def analyse_stock(ticker):
    try:
        stock = yf.Ticker(ticker)
        hist = stock.history(period="5y")
        print(f"Rows: {len(hist)}, Empty: {hist.empty}")
        
        if hist.empty:
            return {"error": f"No data found for {ticker}. Check the ticker symbol."}

        hist["ma_50"] = hist["Close"].rolling(window=50).mean()
        hist["ma_20"] = hist["Close"].rolling(window=20).mean()
    
        delta = hist["Close"].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
        rs = gain / loss
        hist["RSI_14"] = 100 - (100 / (1 + rs))
    
        hist["Daily_Return"] = hist["Close"].pct_change()
        hist["ma_ratio"] = hist["ma_20"] / hist["ma_50"]
        hist["Signal"] = np.where(hist["ma_20"] > hist["ma_50"], "buy", "sell")
        hist["Target"] = np.where(hist["Close"].shift(-1) > hist["Close"], 1, 0)
        hist = hist.dropna()
    
        # ML Model
        X = hist[["Daily_Return", "ma_ratio", "RSI_14"]]
        y = hist["Target"]
        split_index = int(len(X) * 0.8)
        X_train = X.iloc[:split_index]
        X_test = X.iloc[split_index:]
        y_train = y.iloc[:split_index]
        y_test = y.iloc[split_index:]
    
        model = RandomForestClassifier(n_estimators=100, random_state=42)
        model.fit(X_train, y_train)
        predictions = model.predict(X_test)
        accuracy = accuracy_score(y_test, predictions)
    
        # Today's prediction
        X_today = X.iloc[[-1]]
        ai_prediction = "Up" if model.predict(X_today)[0] == 1 else "Down"
    
        # Backtest
        capital = 100000
        position = 0
        cash = capital
    
        for i in range(len(hist)):
        
            price = hist["Close"].iloc[i]
            action = hist["Signal"].iloc[i]
            if action == "buy" and position == 0:
                position = cash // price
                cash -= position * price
            elif action == "sell" and position > 0:
                cash += position * price
                position = 0
    
        final_value = cash + position * hist["Close"].iloc[-1]
        returns = ((final_value - capital) / capital) * 100
        buy_hold = ((hist["Close"].iloc[-1] - hist["Close"].iloc[0]) / hist["Close"].iloc[0]) * 100
        print(f"MA20 sample: {hist['ma_20'].tail(3).tolist()}")
        print(f"MA50 sample: {hist['ma_50'].tail(3).tolist()}")
    
        return {
            "ticker": ticker,
            "price": round(float(hist["Close"].iloc[-1]), 2),
            "signal": hist["Signal"].iloc[-1],
            "rsi": round(float(hist["RSI_14"].iloc[-1]), 2),
            "ai_prediction": ai_prediction,
            "ml_accuracy": round(accuracy * 100, 2),
            "strategy_return": round(returns, 2),
            "buyhold_return": round(buy_hold, 2),
            "dates": hist.index.strftime("%Y-%m-%d").tolist(),
            "prices": [round(p, 2) for p in hist["Close"].tolist()],
            "ma_20": [round(p, 2) for p in hist["ma_20"].tolist()],
            "ma_50": [round(p, 2) for p in hist["ma_50"].tolist()]
        }
    except Exception as e:
        return {"error": f"Error analysing {ticker}: {str(e)}"}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/analyse", methods=["POST"])
def analyse():
    data = request.get_json()
    ticker = data.get("ticker", "RELIANCE.NS")
    result = analyse_stock(ticker)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=False, use_reloader=False)