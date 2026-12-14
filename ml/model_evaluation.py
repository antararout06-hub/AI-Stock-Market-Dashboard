import yfinance as yf
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)


# --------------------------------------------------
# STOCKS
# --------------------------------------------------

stocks = {
    "Reliance Industries": "RELIANCE.NS",
    "TCS": "TCS.NS",
    "Infosys": "INFY.NS",
    "HDFC Bank": "HDFCBANK.NS",
    "ICICI Bank": "ICICIBANK.NS"
}


# --------------------------------------------------
# FUNCTION TO PREPARE DATA
# --------------------------------------------------

def prepare_data(ticker):

    data = yf.download(
        ticker,
        period="5y",
        interval="1d",
        auto_adjust=False
    )

    if isinstance(data.columns, pd.MultiIndex):

        data.columns = (
            data.columns
            .get_level_values(0)
        )

    data = data.dropna(
        subset=["Close"]
    )


    # Moving averages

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


    # RSI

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


    # Target

    data["Tomorrow_Close"] = (
        data["Close"].shift(-1)
    )

    data["Target"] = (
        data["Tomorrow_Close"]
        > data["Close"]
    ).astype(int)


    data = data.dropna()

    return data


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


# --------------------------------------------------
# EVALUATE EACH STOCK
# --------------------------------------------------

for stock_name, ticker in stocks.items():

    print("\n")
    print("=" * 60)
    print(stock_name)
    print("=" * 60)


    data = prepare_data(ticker)


    X = data[features]

    y = data["Target"]


    # 80/20 time-based split

    split = int(
        len(data) * 0.8
    )


    X_train = X.iloc[:split]

    X_test = X.iloc[split:]


    y_train = y.iloc[:split]

    y_test = y.iloc[split:]


    # Model

    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )


    model.fit(
        X_train,
        y_train
    )


    # Predictions

    predictions = model.predict(
        X_test
    )


    # Metrics

    accuracy = accuracy_score(
        y_test,
        predictions
    )

    precision = precision_score(
        y_test,
        predictions,
        zero_division=0
    )

    recall = recall_score(
        y_test,
        predictions,
        zero_division=0
    )

    f1 = f1_score(
        y_test,
        predictions,
        zero_division=0
    )

    cm = confusion_matrix(
        y_test,
        predictions
    )


    # Display

    print(
        f"Accuracy  : {accuracy * 100:.2f}%"
    )

    print(
        f"Precision : {precision * 100:.2f}%"
    )

    print(
        f"Recall    : {recall * 100:.2f}%"
    )

    print(
        f"F1 Score  : {f1 * 100:.2f}%"
    )

    print("\nConfusion Matrix:")

    print(cm)


    # Feature importance

    print("\nFeature Importance:")

    importance = model.feature_importances_

    for feature, value in zip(
        features,
        importance
    ):

        print(
            f"{feature}: "
            f"{value:.4f}"
        )
        