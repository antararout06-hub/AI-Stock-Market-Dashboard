import streamlit as st
from datetime import datetime


def initialize_paper_trading():

    if "virtual_cash" not in st.session_state:
        st.session_state.virtual_cash = 100000.0

    if "portfolio" not in st.session_state:
        st.session_state.portfolio = {}

    if "transactions" not in st.session_state:
        st.session_state.transactions = []


def buy_stock(stock_name, quantity, price):

    quantity = int(quantity)
    price = float(price)

    total_cost = quantity * price

    if quantity <= 0:
        return False, "Quantity must be greater than 0."

    if total_cost > st.session_state.virtual_cash:
        return False, "Insufficient virtual cash."

    st.session_state.virtual_cash -= total_cost

    if stock_name in st.session_state.portfolio:

        old_quantity = st.session_state.portfolio[stock_name]["quantity"]
        old_price = st.session_state.portfolio[stock_name]["buy_price"]

        new_quantity = old_quantity + quantity

        average_price = (
            (old_quantity * old_price) +
            (quantity * price)
        ) / new_quantity

        st.session_state.portfolio[stock_name]["quantity"] = new_quantity
        st.session_state.portfolio[stock_name]["buy_price"] = average_price

    else:

        st.session_state.portfolio[stock_name] = {
            "quantity": quantity,
            "buy_price": price
        }

    st.session_state.transactions.append({
        "Date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Stock": stock_name,
        "Action": "BUY",
        "Quantity": quantity,
        "Price": price,
        "Total": total_cost
    })

    return True, f"Bought {quantity} shares of {stock_name}."


def sell_stock(stock_name, quantity, price):

    quantity = int(quantity)
    price = float(price)

    if quantity <= 0:
        return False, "Quantity must be greater than 0."

    if stock_name not in st.session_state.portfolio:
        return False, "You do not own this stock."

    owned_quantity = st.session_state.portfolio[stock_name]["quantity"]

    if quantity > owned_quantity:
        return False, f"You only own {owned_quantity} shares."

    total_value = quantity * price

    st.session_state.virtual_cash += total_value

    remaining_quantity = owned_quantity - quantity

    if remaining_quantity == 0:
        del st.session_state.portfolio[stock_name]
    else:
        st.session_state.portfolio[stock_name]["quantity"] = remaining_quantity

    st.session_state.transactions.append({
        "Date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Stock": stock_name,
        "Action": "SELL",
        "Quantity": quantity,
        "Price": price,
        "Total": total_value
    })

    return True, f"Sold {quantity} shares of {stock_name}."


def show_paper_trading(stock_name, current_price):

    initialize_paper_trading()

    st.divider()

    st.header("💰 Paper Trading")

    st.info(
        "Educational simulation only. "
        "All money is virtual. No real transactions are made."
    )

    portfolio_value = 0

    for stock, data in st.session_state.portfolio.items():

        if stock == stock_name:
            market_price = current_price
        else:
            market_price = data["buy_price"]

        portfolio_value += data["quantity"] * market_price

    total_account_value = (
        st.session_state.virtual_cash +
        portfolio_value
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Virtual Cash",
            f"₹{st.session_state.virtual_cash:,.2f}"
        )

    with col2:
        st.metric(
            "Portfolio Value",
            f"₹{portfolio_value:,.2f}"
        )

    with col3:
        st.metric(
            "Total Account Value",
            f"₹{total_account_value:,.2f}"
        )

    st.subheader(f"Trade {stock_name}")

    st.write(
        f"Current Price: **₹{current_price:,.2f}**"
    )

    quantity = st.number_input(
        "Number of Shares",
        min_value=1,
        value=1,
        step=1
    )

    total_amount = quantity * current_price

    st.write(
        f"Transaction Value: **₹{total_amount:,.2f}**"
    )

    buy_col, sell_col = st.columns(2)

    with buy_col:

        if st.button(
            "🟢 BUY",
            use_container_width=True
        ):

            success, message = buy_stock(
                stock_name,
                quantity,
                current_price
            )

            if success:
                st.success(message)
                st.rerun()
            else:
                st.error(message)

    with sell_col:

        if st.button(
            "🔴 SELL",
            use_container_width=True
        ):

            success, message = sell_stock(
                stock_name,
                quantity,
                current_price
            )

            if success:
                st.success(message)
                st.rerun()
            else:
                st.error(message)

    st.divider()

    st.subheader("📊 My Portfolio")

    if not st.session_state.portfolio:

        st.info(
            "Your portfolio is empty. "
            "Buy stocks using virtual money."
        )

    else:

        portfolio_rows = []

        for stock, data in st.session_state.portfolio.items():

            quantity_owned = data["quantity"]
            buy_price = data["buy_price"]

            if stock == stock_name:
                market_price = current_price
            else:
                market_price = buy_price

            current_value = quantity_owned * market_price
            invested_value = quantity_owned * buy_price
            profit_loss = current_value - invested_value

            portfolio_rows.append({
                "Stock": stock,
                "Quantity": quantity_owned,
                "Buy Price": f"₹{buy_price:,.2f}",
                "Current Price": f"₹{market_price:,.2f}",
                "Investment": f"₹{invested_value:,.2f}",
                "Current Value": f"₹{current_value:,.2f}",
                "P/L": f"₹{profit_loss:,.2f}"
            })

        st.dataframe(
            portfolio_rows,
            use_container_width=True
        )

    st.divider()

    st.subheader("📜 Transaction History")

    if not st.session_state.transactions:

        st.info("No transactions yet.")

    else:

        st.dataframe(
            st.session_state.transactions,
            use_container_width=True
        )
        st.divider()

st.subheader("⚙️ Account")

if st.button("🔄 Reset Account"):

    st.session_state.virtual_cash = 100000.0
    st.session_state.portfolio = {}
    st.session_state.transactions = []

    st.success("Account reset! You have ₹1,00,000 virtual money.")

    st.rerun()
    st.divider()

st.subheader("⚙️ Account")

if st.button("🔄 Reset Account", key="reset_account_button"):
    st.session_state.virtual_cash = 100000.0
    st.session_state.portfolio = {}
    st.session_state.transactions = []

    st.success("Account reset! You have ₹1,00,000 virtual money.")

    st.rerun()