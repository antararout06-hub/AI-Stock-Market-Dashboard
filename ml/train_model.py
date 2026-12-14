import yfinance as yf
import pandas as pd
import numpy as np

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib


# --------------------------------------------------
# 1. DOWNLOAD STOCK DATA
# --------------------------------------------------

ticker = "RELIANCE.NS"

print("Downloading stock data...")

data = yf.download(
    ticker,
    period="5y",
    interval="1d",
    auto_adjust=False
)


# --------------------------------------------------
# 2. FIX YFINANCE COLUMNS
# --------------------------------------------------

if isinstance(data.columns, pd.MultiIndex):
    data.columns = data.columns.get_level_values(0)


# --------------------------------------------------
# 3. REMOVE MISSING VALUES
# --------------------------------------------------

data = data.dropna()


# --------------------------------------------------
# 4. CALCULATE MOVING AVERAGES
# --------------------------------------------------

data["MA20"] = data["Close"].rolling(
    window=20
).mean()

data["MA50"] = data["Close"].rolling(
    window=50
).mean()


# --------------------------------------------------
# 5. CALCULATE RSI
# --------------------------------------------------

delta = data["Close"].diff()

gain = delta.where(
    delta > 0,
    0
)

loss = -delta.where(
    delta < 0,
    0
)

average_gain = gain.rolling(
    window=14
).mean()

average_loss = loss.rolling(
    window=14
).mean()

rs = average_gain / average_loss

data["RSI"] = 100 - (
    100 / (1 + rs)
)


# --------------------------------------------------
# 6. CREATE TARGET
# --------------------------------------------------

data["Tomorrow_Close"] = data["Close"].shift(-1)

data["Target"] = (
    data["Tomorrow_Close"] > data["Close"]
).astype(int)


# --------------------------------------------------
# 7. REMOVE MISSING VALUES
# --------------------------------------------------

data = data.dropna()


# --------------------------------------------------
# 8. SELECT FEATURES
# --------------------------------------------------

features = [
    "Close",
    "Volume",
    "MA20",
    "MA50",
    "RSI"
]

X = data[features]

y = data["Target"]


# --------------------------------------------------
# 9. TRAIN / TEST SPLIT
# --------------------------------------------------

split = int(len(data) * 0.8)

X_train = X.iloc[:split]

X_test = X.iloc[split:]

y_train = y.iloc[:split]

y_test = y.iloc[split:]


# --------------------------------------------------
# 10. CREATE RANDOM FOREST
# --------------------------------------------------

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)


# --------------------------------------------------
# 11. TRAIN MODEL
# --------------------------------------------------

print("Training model...")

model.fit(
    X_train,
    y_train
)


# --------------------------------------------------
# 12. MAKE PREDICTIONS
# --------------------------------------------------

predictions = model.predict(
    X_test
)


# --------------------------------------------------
# 13. EVALUATE MODEL
# --------------------------------------------------

accuracy = accuracy_score(
    y_test,
    predictions
)

print()
print("Model Accuracy:")
print(f"{accuracy * 100:.2f}%")

print()
print("Classification Report:")
print(
    classification_report(
        y_test,
        predictions
    )
)


# --------------------------------------------------
# 14. SAVE MODEL
# --------------------------------------------------

joblib.dump(
    model,
    "stock_model.pkl"
)

print()
print("Model saved successfully!")