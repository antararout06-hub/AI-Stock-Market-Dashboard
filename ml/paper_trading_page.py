import streamlit as st
from datetime import datetime


def initialize_paper_trading():
    """Initialize virtual trading account."""

    if "virtual_cash" not in st.session_state:
        st.session_state.virtual_cash = 100000.0

    if "portfolio" not in st.session_state:
        st.session_state.portfolio = {}

    if "transactions" not in st.session_state:
        st.session_state.transactions = []


def buy_stock(stock_name, quantity, price):
    """Buy stock using virtual money."""

    quantity = int(quantity)
    price = float(price)

    total_cost = quantity * price

    if quantity <= 0:
        return False, "Quantity must be greater than 0."

    if total_cost > st.session_state.virtual_cash:
        return False, "Insufficient virtual cash."

    # Deduct virtual money
    st.session_state.virtual_cash -= total_cost

    # Add stock to portfolio
    if stock_name in st.session_state.portfolio:

        old_quantity = st.session_state.portfolio[stock_name]["quantity"]
        old_price = st.session_state.portfolio[stock_name]["buy_price"]

        new_quantity = old_quantity + quantity

        # Calculate average buying price
        average_price = (
            (old_quantity * old_price) + (quantity * price)
        ) / new_quantity

        st.session_state.portfolio[stock_name]["quantity"] = new_quantity
        st.session_state.portfolio[stock_name]["buy_price"] = average_price

    else:

        st.session_state.portfolio[stock_name] = {
            "quantity": quantity,
            "buy_price": price
        }

    # Record transaction
    st.session_state.transactions.append({
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "stock": stock_name,
        "action": "BUY",
        "quantity": quantity,
        "price": price,
        "total": total_cost
    })

    return True, f"Bought {quantity} shares of {stock_name}."


def sell_stock(stock_name, quantity, price):
    """Sell stock using virtual trading."""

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

    # Add virtual money
    st.session_state.virtual_cash += total_value

    # Reduce holdings
    remaining_quantity = owned_quantity - quantity

    if remaining_quantity == 0:
        del st.session_state.portfolio[stock_name]
    else:
        st.session_state.portfolio[stock_name]["quantity"] = remaining_quantity

    # Record transaction
    st.session_state.transactions.append({
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "stock": stock_name,
        "action": "SELL",
        "quantity": quantity,
        "price": price,
        "total": total_value
    })

    return True, f"Sold {quantity} shares of {stock_name}."


def show_paper_trading(stock_name, current_price):
    """Display the paper trading interface."""

    initialize_paper_trading()

    st.divider()

    st.header("💰 Paper Trading")

    st.info(
        "This is an educational simulation. "
        "All money shown here is virtual and no real transactions are made."
    )

    # Account summary
    portfolio_value = 0

    for stock, data in st.session_state.portfolio.items():

        # Current price of selected stock is only available here.
        # For other stocks, use their original buy price as a fallback.
        if stock == stock_name:
            market_price = current_price
        else:
            market_price = data["buy_price"]

        portfolio_value += data["quantity"] * market_price

    total_account_value = (
        st.session_state.virtual_cash + portfolio_value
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

    st.write(f"Current Price: **₹{current_price:,.2f}**")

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

    # Portfolio
    st.divider()

    st.subheader("📊 My Portfolio")

    if len(st.session_state.portfolio) == 0:

        st.info(
            "Your portfolio is empty. "
            "Buy some stocks using virtual money."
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

    # Transaction history
    st.divider()

    st.subheader("📜 Transaction History")

    if len(st.session_state.transactions) == 0:

        st.info("No transactions yet.")

    else:

        st.dataframe(
            st.session_state.transactions,
            use_container_width=True
        )