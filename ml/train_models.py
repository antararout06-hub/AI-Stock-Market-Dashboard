import yfinance as yf
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

import joblib
import os


# --------------------------------------------------
# STOCKS
# --------------------------------------------------

stocks = {
    "reliance": "RELIANCE.NS",
    "tcs": "TCS.NS",
    "infosys": "INFY.NS",
    "hdfc": "HDFCBANK.NS",
    "icici": "ICICIBANK.NS"
}


# --------------------------------------------------
# CREATE MODEL DIRECTORY
# --------------------------------------------------

os.makedirs("ml", exist_ok=True)


# --------------------------------------------------
# TRAIN EACH STOCK
# --------------------------------------------------

for stock_name, ticker in stocks.items():

    print("\n" + "=" * 50)

    print(f"Training model for {stock_name}")

    print("=" * 50)


    # --------------------------------------------------
    # DOWNLOAD DATA
    # --------------------------------------------------

    data = yf.download(
        ticker,
        period="5y",
        interval="1d",
        auto_adjust=False
    )


    if data.empty:

        print(
            f"Could not download data for {stock_name}"
        )

        continue


    # --------------------------------------------------
    # FIX MULTIINDEX
    # --------------------------------------------------

    if isinstance(
        data.columns,
        pd.MultiIndex
    ):

        data.columns = (
            data.columns
            .get_level_values(0)
        )


    # --------------------------------------------------
    # REMOVE MISSING VALUES
    # --------------------------------------------------

    data = data.dropna(
        subset=["Close"]
    )


    # --------------------------------------------------
    # MOVING AVERAGES
    # --------------------------------------------------

    data["MA20"] = (
        data["Close"]
        .rolling(20)
        .mean()
    )


    data["MA50"] = (
        data["Close"]
        .rolling(50)
        .mean()
    )


    # --------------------------------------------------
    # RSI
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


    average_gain = (
        gain
        .rolling(14)
        .mean()
    )


    average_loss = (
        loss
        .rolling(14)
        .mean()
    )


    rs = (
        average_gain /
        average_loss
    )


    data["RSI"] = (
        100 -
        (100 / (1 + rs))
    )


    # --------------------------------------------------
    # TARGET
    # --------------------------------------------------

    data["Tomorrow_Close"] = (
        data["Close"].shift(-1)
    )


    data["Target"] = (
        data["Tomorrow_Close"] >
        data["Close"]
    ).astype(int)


    # --------------------------------------------------
    # REMOVE NaN
    # --------------------------------------------------

    data = data.dropna()


    # --------------------------------------------------
    # FEATURES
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
    # TRAIN / TEST SPLIT
    # --------------------------------------------------

    split = int(
        len(data) * 0.8
    )


    X_train = X.iloc[:split]

    X_test = X.iloc[split:]


    y_train = y.iloc[:split]

    y_test = y.iloc[split:]


    # --------------------------------------------------
    # RANDOM FOREST
    # --------------------------------------------------

    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )


    # --------------------------------------------------
    # TRAIN
    # --------------------------------------------------

    model.fit(
        X_train,
        y_train
    )


    # --------------------------------------------------
    # TEST
    # --------------------------------------------------

    predictions = model.predict(
        X_test
    )


    accuracy = accuracy_score(
        y_test,
        predictions
    )


    print(
        f"Accuracy: {accuracy * 100:.2f}%"
    )


    # --------------------------------------------------
    # SAVE MODEL
    # --------------------------------------------------

    model_path = os.path.join(
        "ml",
        f"{stock_name}_model.pkl"
    )


    joblib.dump(
        model,
        model_path
    )


    print(
        f"Saved: {model_path}"
    )


print("\nAll models trained successfully!")