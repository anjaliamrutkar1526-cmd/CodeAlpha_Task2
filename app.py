
import streamlit as st
import pandas as pd

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 400,
    "AMZN": 180
}

st.set_page_config(
    page_title="Stock Portfolio Tracker",
    page_icon="📈"
)

if "portfolio" not in st.session_state:
    st.session_state.portfolio = []

st.title("📈 Stock Portfolio Tracker")

st.write("Add multiple stocks at once and calculate your total investment.")

number_of_stocks = st.number_input(
    "How many stocks do you want to add?",
    min_value=1,
    max_value=10,
    value=3,
    step=1
)

st.subheader("Enter Stock Details")

selected_stocks = []
quantities = []

for i in range(number_of_stocks):

    st.markdown(f"### Stock {i + 1}")

    col1, col2, col3 = st.columns(3)

    with col1:
        stock = st.selectbox(
            "Select Stock",
            list(stock_prices.keys()),
            key=f"stock_{i}"
        )

    price = stock_prices[stock]

    with col2:
        st.write("Current Price")
        st.info(f"₹{price}")

    with col3:
        quantity = st.number_input(
            "Quantity",
            min_value=1,
            value=1,
            step=1,
            key=f"quantity_{i}"
        )

    selected_stocks.append(stock)
    quantities.append(quantity)

    st.divider()

if st.button("➕ Add All Stocks to Portfolio", type="primary"):

    for i in range(number_of_stocks):

        stock = selected_stocks[i]
        quantity = quantities[i]
        price = stock_prices[stock]

        investment = price * quantity

        st.session_state.portfolio.append({
            "Stock": stock,
            "Quantity": quantity,
            "Price": price,
            "Investment": investment
        })

    st.success(f"✅ {number_of_stocks} stocks added successfully!")

st.divider()

st.subheader("📊 Your Portfolio")

if len(st.session_state.portfolio) > 0:

    df = pd.DataFrame(st.session_state.portfolio)

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    total_investment = df["Investment"].sum()
    total_shares = df["Quantity"].sum()

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "💰 Total Investment",
            f"₹{total_investment}"
        )

    with col2:
        st.metric(
            "📦 Total Shares",
            total_shares
        )

    if st.button("🗑️ Clear Portfolio"):

        st.session_state.portfolio = []

        st.rerun()

else:

    st.info(
        "Your portfolio is empty. Enter stock details above."
    )

st.divider()

st.caption("Stock Portfolio Tracker | Python + Streamlit")

