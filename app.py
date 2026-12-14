import os
import base64
import streamlit as st


# ==========================================
# LOAD BULL BACKGROUND IMAGE
# ==========================================

image_path = os.path.join(
    os.path.dirname(__file__),
    "assets",
    "bull_stock.png"
)

if os.path.exists(image_path):
    with open(image_path, "rb") as image_file:
        encoded_image = base64.b64encode(
            image_file.read()
        ).decode()

    st.markdown(
        f"""
        <style>

        .stApp {{
            background-image:
                linear-gradient(
                    90deg,
                    rgba(0, 0, 0, 0.98) 0%,
                    rgba(0, 0, 0, 0.90) 45%,
                    rgba(0, 0, 0, 0.45) 100%
                ),
                url("data:image/png;base64,{encoded_image}");

            background-size: cover;
            background-position: right center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}

        </style>
        """,
        unsafe_allow_html=True
    )

else:
    st.warning("Background image not found!")
import streamlit as st
import base64
import os

# ==========================================
# BULL + STOCK MARKET BACKGROUND
# ==========================================

image_path = os.path.join(
    os.path.dirname(__file__),
    "assets",
    "bull_stock.png"
)

if os.path.exists(image_path):

    with open(image_path, "rb") as image:
        encoded_image = base64.b64encode(
            image.read()
        ).decode()

    st.markdown(
        f"""
        <style>

        .stApp {{
            background-image:
                linear-gradient(
                    90deg,
                    rgba(0,0,0,0.98) 0%,
                    rgba(0,0,0,0.90) 40%,
                    rgba(0,0,0,0.45) 100%
                ),
                url("data:image/png;base64,{encoded_image}");

            background-size: cover;
            background-position: center right;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}

        /* Sidebar */
        [data-testid="stSidebar"] {{
            background-color: rgba(0,0,0,0.96);
        }}

        /* Main text */
        h1, h2, h3, p, label {{
            color: white !important;
        }}

        /* Green metric values */
        [data-testid="stMetricValue"] {{
            color: #00ff66 !important;
        }}

        /* Metric boxes */
        [data-testid="stMetric"] {{
            background-color: rgba(0,0,0,0.75);
            border: 1px solid #00cc55;
            border-radius: 12px;
            padding: 15px;
        }}

        /* Buttons */
        .stButton > button {{
            background-color: #00b84d;
            color: white;
            border: none;
            border-radius: 8px;
            font-weight: bold;
        }}

        .stButton > button:hover {{
            background-color: #00ff66;
            color: black;
        }}

        </style>
        """,
        unsafe_allow_html=True
    )

else:

    # If image is missing, keep black background
    st.markdown(
        """
        <style>
        .stApp {
            background-color: #050505;
        }
        </style>
        """,
        unsafe_allow_html=True
    )
import streamlit as st
import yfinance as yf
import pandas as pd
import joblib
import os
import base64


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="AI Stock Market Dashboard",
    page_icon="📈",
    layout="wide"
)


# ============================================================
# LOAD BULL BACKGROUND IMAGE
# ============================================================

image_path = os.path.join(
    os.path.dirname(__file__),
    "assets",
    "bull_stock.png"
)

if os.path.exists(image_path):

    with open(image_path, "rb") as f:
        image_data = base64.b64encode(
            f.read()
        ).decode()

    background = f"""
        background-image:
        linear-gradient(
            90deg,
            rgba(0,0,0,0.98) 0%,
            rgba(0,0,0,0.92) 45%,
            rgba(0,0,0,0.45) 100%
        ),
        url("data:image/png;base64,{image_data}");

        background-size: cover;
        background-position: center right;
        background-attachment: fixed;
        background-repeat: no-repeat;
    """

else:

    background = """
        background-color: #050505;
    """


# ============================================================
# STOCK MARKET DARK THEME
# ============================================================

st.markdown(
    f"""
    <style>

    /* MAIN BACKGROUND */

    .stApp {{
        {background}
        color: white;
    }}


    /* SIDEBAR */

    [data-testid="stSidebar"] {{
        background-color: rgba(3, 6, 4, 0.97);
        border-right: 1px solid #183522;
    }}

    [data-testid="stSidebar"] * {{
        color: white !important;
    }}


    /* HEADINGS */

    h1, h2, h3 {{
        color: white !important;
        font-weight: 800 !important;
    }}


    /* NORMAL TEXT */

    p, label {{
        color: #d0d0d0 !important;
    }}


    /* METRIC CARDS */

    [data-testid="stMetric"] {{
        background: rgba(7, 13, 9, 0.93);
        border: 1px solid #1d3b27;
        border-radius: 15px;
        padding: 18px;
        box-shadow:
            0 0 20px rgba(0, 255, 100, 0.06);
    }}


    [data-testid="stMetricLabel"] {{
        color: #aaaaaa !important;
    }}


    [data-testid="stMetricValue"] {{
        color: #00e676 !important;
        font-weight: 800 !important;
    }}


    /* BUTTONS */

    .stButton > button {{
        background: linear-gradient(
            135deg,
            #00a83b,
            #00e676
        );

        color: white;
        border: none;
        border-radius: 9px;
        font-weight: bold;
        min-height: 42px;
    }}


    .stButton > button:hover {{
        background: #00ff66;
        color: black;

        box-shadow:
            0 0 20px rgba(0,255,100,0.5);
    }}


    /* SELECT BOX */

    div[data-baseweb="select"] > div {{
        background-color: #0b100d;
        color: white;
        border: 1px solid #284431;
        border-radius: 8px;
    }}


    /* INPUT */

    .stNumberInput input {{
        background-color: #0b100d !important;
        color: white !important;
        border: 1px solid #284431 !important;
    }}


    /* DATA TABLE */

    [data-testid="stDataFrame"] {{
        border: 1px solid #1d3b27;
        border-radius: 12px;
    }}


    /* DIVIDER */

    hr {{
        border-color: #1b3322;
    }}


    /* CUSTOM TITLE */

    .stock-title {{
        font-size: 40px;
        font-weight: 900;
        color: white;
        margin-bottom: 5px;
    }}

    .stock-title span {{
        color: #00e676;
    }}

    .stock-subtitle {{
        color: #8f9b93;
        font-size: 16px;
        margin-bottom: 25px;
    }}


    /* SECTION CARD */

    .stock-card {{
        background: rgba(5, 10, 7, 0.92);
        border: 1px solid #1d3b27;
        border-radius: 15px;
        padding: 20px;
    }}


    /* HIDE STREAMLIT FOOTER */

    footer {{
        visibility: hidden;
    }}

    #MainMenu {{
        visibility: hidden;
    }}

    </style>
    """,
    unsafe_allow_html=True
)
import streamlit as st
import yfinance as yf
import pandas as pd
import joblib
import os
import base64


# ============================================================
# PAGE SETTINGS
# ============================================================

st.set_page_config(
    page_title="AI Stock Dashboard",
    page_icon="📈",
    layout="wide"
)


# ============================================================
# BACKGROUND IMAGE
# ============================================================

background_image = ""

image_path = os.path.join(
    os.path.dirname(__file__),
    "assets",
    "bull_stock_background.png"
)

if os.path.exists(image_path):
    with open(image_path, "rb") as image_file:
        encoded_image = base64.b64encode(
            image_file.read()
        ).decode()

    background_image = f"""
    background-image:
        linear-gradient(
            90deg,
            rgba(0,0,0,0.98) 0%,
            rgba(0,0,0,0.94) 55%,
            rgba(0,0,0,0.55) 100%
        ),
        url("data:image/png;base64,{encoded_image}");
    """


# ============================================================
# PREMIUM DARK STOCK MARKET THEME
# ============================================================

st.markdown(
    f"""
    <style>

    /* ================= MAIN BACKGROUND ================= */

    .stApp {{
        background-color: #050505;
        {background_image}
        background-size: cover;
        background-position: right center;
        background-attachment: fixed;
    }}


    /* ================= SIDEBAR ================= */

    [data-testid="stSidebar"] {{
        background-color: rgba(5, 8, 6, 0.97);
        border-right: 1px solid #1b3022;
    }}

    [data-testid="stSidebar"] * {{
        color: #ffffff;
    }}


    /* ================= HEADINGS ================= */

    h1, h2, h3 {{
        color: #ffffff !important;
        font-weight: 800 !important;
    }}

    p {{
        color: #cccccc !important;
    }}


    /* ================= METRIC CARDS ================= */

    [data-testid="stMetric"] {{
        background: rgba(10, 15, 12, 0.92);
        border: 1px solid #1d3324;
        border-radius: 14px;
        padding: 18px;
        box-shadow: 0 0 18px rgba(0, 255, 100, 0.05);
    }}

    [data-testid="stMetricLabel"] {{
        color: #aaaaaa !important;
    }}

    [data-testid="stMetricValue"] {{
        color: #00e676 !important;
        font-weight: 800 !important;
    }}


    /* ================= BUTTONS ================= */

    .stButton > button {{
        width: 100%;
        background: linear-gradient(
            135deg,
            #00a83b,
            #00d957
        );
        color: white;
        border: none;
        border-radius: 9px;
        font-weight: 700;
        min-height: 42px;
    }}

    .stButton > button:hover {{
        background: #00e676;
        color: black;
        box-shadow: 0 0 18px rgba(0, 255, 100, 0.35);
    }}


    /* ================= SELECT BOX ================= */

    div[data-baseweb="select"] > div {{
        background-color: #0b100d;
        color: white;
        border: 1px solid #263c2c;
        border-radius: 8px;
    }}


    /* ================= NUMBER INPUT ================= */

    .stNumberInput input {{
        background-color: #0b100d !important;
        color: white !important;
        border: 1px solid #263c2c !important;
        border-radius: 8px;
    }}


    /* ================= DATAFRAME ================= */

    [data-testid="stDataFrame"] {{
        background-color: #080c0a;
        border: 1px solid #1c3023;
        border-radius: 12px;
    }}


    /* ================= ALERTS ================= */

    [data-testid="stAlert"] {{
        border-radius: 10px;
    }}


    /* ================= DIVIDER ================= */

    hr {{
        border-color: #1b2d21;
    }}


    /* ================= CUSTOM TITLE ================= */

    .dashboard-title {{
        font-size: 38px;
        font-weight: 800;
        color: white;
        margin-bottom: 5px;
    }}

    .dashboard-title span {{
        color: #00e676;
    }}

    .dashboard-subtitle {{
        color: #8f9b93;
        font-size: 16px;
        margin-bottom: 25px;
    }}


    /* ================= GREEN TEXT ================= */

    .green-text {{
        color: #00e676;
        font-weight: 700;
    }}


    /* ================= HIDE STREAMLIT MENU/FOOTER ================= */

    #MainMenu {{
        visibility: hidden;
    }}

    footer {{
        visibility: hidden;
    }}

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# PAPER TRADING
# ============================================================

from paper_trading_page import show_paper_trading


# ============================================================
# STOCK INFORMATION
# ============================================================

stock_options = {
    "Reliance Industries": "RELIANCE.NS",
    "TCS": "TCS.NS",
    "Infosys": "INFY.NS",
    "HDFC Bank": "HDFCBANK.NS",
    "ICICI Bank": "ICICIBANK.NS"
}


# ============================================================
# MODEL FILES
# ============================================================

model_files = {
    "Reliance Industries": "reliance_model.pkl",
    "TCS": "tcs_model.pkl",
    "Infosys": "infosys_model.pkl",
    "HDFC Bank": "hdfc_model.pkl",
    "ICICI Bank": "icici_model.pkl"
}


# ============================================================
# TITLE
# ============================================================

st.markdown(
    """
    <div class="dashboard-title">
        📈 AI STOCK MARKET <span>DASHBOARD</span>
    </div>

    <div class="dashboard-subtitle">
        Real-time Data • AI/ML Predictions • Technical Analysis •
        Paper Trading
    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.header("⚙️ Dashboard Settings")

selected_stock = st.sidebar.selectbox(
    "Select Stock",
    list(stock_options.keys())
)

period = st.sidebar.selectbox(
    "Select Time Period",
    ["1mo", "6mo", "1y", "5y"],
    index=2
)


# ============================================================
# SELECT TICKER
# ============================================================

ticker = stock_options[selected_stock]


# ============================================================
# LOAD MODEL
# ============================================================

model_path = os.path.join(
    os.path.dirname(__file__),
    "ml",
    model_files[selected_stock]
)

if not os.path.exists(model_path):

    st.error(
        f"Model file not found: {model_files[selected_stock]}"
    )

    st.stop()


try:

    model = joblib.load(model_path)

except Exception as e:

    st.error(
        f"Unable to load AI model: {e}"
    )

    st.stop()


# ============================================================
# DOWNLOAD STOCK DATA
# ============================================================

try:

    data = yf.download(
        ticker,
        period=period,
        interval="1d",
        auto_adjust=False,
        progress=False
    )

except Exception as e:

    st.error(
        f"Unable to retrieve stock data: {e}"
    )

    st.stop()


# ============================================================
# CHECK DATA
# ============================================================

if data.empty:

    st.error(
        "Unable to retrieve stock data. "
        "Please try again."
    )

    st.stop()


# ============================================================
# FIX YFINANCE MULTIINDEX
# ============================================================

if isinstance(data.columns, pd.MultiIndex):

    data.columns = data.columns.get_level_values(0)


# ============================================================
# REMOVE MISSING VALUES
# ============================================================

data = data.dropna(
    subset=["Close"]
)


if len(data) < 2:

    st.error(
        "Not enough stock data available."
    )

    st.stop()


# ============================================================
# MOVING AVERAGE 20
# ============================================================

data["MA20"] = (
    data["Close"]
    .rolling(20)
    .mean()
)


# ============================================================
# MOVING AVERAGE 50
# ============================================================

data["MA50"] = (
    data["Close"]
    .rolling(50)
    .mean()
)


# ============================================================
# RSI
# ============================================================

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

rs = average_gain / average_loss

data["RSI"] = (
    100 -
    (100 / (1 + rs))
)


# ============================================================
# CURRENT PRICE
# ============================================================

latest_close = float(
    data["Close"].iloc[-1]
)

previous_close = float(
    data["Close"].iloc[-2]
)


# ============================================================
# PRICE CHANGE
# ============================================================

change = (
    latest_close -
    previous_close
)

change_percent = (
    change /
    previous_close
) * 100


# ============================================================
# DASHBOARD METRICS
# ============================================================

st.subheader(
    f"📌 {selected_stock}"
)

col1, col2, col3, col4 = st.columns(4)


with col1:

    st.metric(
        "Current Price",
        f"₹{latest_close:,.2f}"
    )


with col2:

    st.metric(
        "Daily Change",
        f"₹{change:,.2f}"
    )


with col3:

    st.metric(
        "Change %",
        f"{change_percent:.2f}%"
    )


with col4:

    volume = int(
        data["Volume"].iloc[-1]
    )

    st.metric(
        "Volume",
        f"{volume:,}"
    )


# ============================================================
# STOCK PRICE CHART
# ============================================================

st.subheader(
    "📊 Stock Price Chart"
)

chart_data = data[
    ["Close", "MA20", "MA50"]
]

st.line_chart(
    chart_data
)


# ============================================================
# RSI
# ============================================================

st.subheader(
    "📉 RSI Indicator"
)

st.line_chart(
    data["RSI"]
)


# ============================================================
# AI PREDICTION
# ============================================================

st.subheader(
    "🤖 AI Stock Trend Prediction"
)

prediction_data = data.dropna(
    subset=[
        "Close",
        "Volume",
        "MA20",
        "MA50",
        "RSI"
    ]
)


if prediction_data.empty:

    st.warning(
        "Not enough data available to "
        "generate an AI prediction."
    )

else:

    latest_features = prediction_data[
        [
            "Close",
            "Volume",
            "MA20",
            "MA50",
            "RSI"
        ]
    ].iloc[-1:].copy()


    try:

        prediction = model.predict(
            latest_features
        )[0]

        probabilities = model.predict_proba(
            latest_features
        )[0]

        confidence = (
            max(probabilities) * 100
        )


        if prediction == 1:

            st.success(
                "🟢 Predicted Trend: UP"
            )

        else:

            st.error(
                "🔴 Predicted Trend: DOWN"
            )


        st.metric(
            "Model Confidence",
            f"{confidence:.2f}%"
        )


    except Exception as e:

        st.error(
            f"AI prediction could not be generated: {e}"
        )


# ============================================================
# HISTORICAL DATA
# ============================================================

st.subheader(
    "📋 Historical Data"
)

st.dataframe(
    data.tail(20),
    use_container_width=True
)


# ============================================================
# PAPER TRADING
# ============================================================

st.divider()

st.subheader(
    "💰 Paper Trading"
)

show_paper_trading(
    stock_name=selected_stock,
    current_price=float(latest_close)
)


# ============================================================
# DISCLAIMER
# ============================================================

st.divider()

st.warning(
    "⚠️ Educational Simulation Only: "
    "This dashboard uses virtual money for learning. "
    "It does not execute real trades or provide financial advice."
)
from paper_trading_page import show_paper_trading
stock_options = {
    "Reliance Industries": "RELIANCE.NS",
    "TCS": "TCS.NS",
    "Infosys": "INFY.NS",
    "HDFC Bank": "HDFCBANK.NS",
    "ICICI Bank": "ICICIBANK.NS"
}
model_files = {
    "Reliance Industries": "reliance_model.pkl",
    "TCS": "tcs_model.pkl",
    "Infosys": "infosys_model.pkl",
    "HDFC Bank": "hdfc_model.pkl",
    "ICICI Bank": "icici_model.pkl"
}