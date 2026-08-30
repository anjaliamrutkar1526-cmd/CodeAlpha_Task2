# 📈 Stock Portfolio Tracker

A simple Python project to track stock investments and calculate the total investment in a portfolio.

## About the Project

Stock Portfolio Tracker allows users to select stocks, enter the quantity they want to buy, and calculate the investment amount.

The project is created using Python. A Streamlit version is also included to provide a simple user interface.

## Features

* Display available stocks and their prices
* Add multiple stocks to the portfolio
* Enter the quantity of each stock
* Calculate investment for each stock
* Calculate total investment
* Display the complete portfolio
* Simple and easy-to-use interface

## Technologies Used

* Python
* Streamlit
* Pandas

## Stocks Included

The current version includes:

* AAPL
* TSLA
* GOOGL
* MSFT
* AMZN

## Project Structure

```text
Stock_Tracker/
│
├── stock_tracker.py
├── app.py
└── README.md
```

## How to Run

### Run the Python version

Open the project folder in VS Code or PowerShell and run:

```bash
python stock_tracker.py
```

### Run the Streamlit version

First make sure Streamlit is installed:

```bash
pip install streamlit pandas
```

Then run:

```bash
python -m streamlit run app.py
```

The Streamlit application will open in your browser.

## How It Works

1. The program displays the available stocks and their prices.
2. The user enters the number of stocks they want to add.
3. The user enters the stock name.
4. The program displays the stock price.
5. The user enters the quantity.
6. The investment amount is calculated.
7. The selected stocks are added to the portfolio.
8. The total investment is displayed at the end.

## Example

```text
Available Stocks and Prices:

AAPL : ₹180
TSLA : ₹250
GOOGL : ₹140
MSFT : ₹400
AMZN : ₹180

How many stocks do you want to add? 2

--- Stock 1 ---
Enter stock name: AAPL
Current price of AAPL: ₹180
Enter quantity: 5
Investment in AAPL: ₹900

--- Stock 2 ---
Enter stock name: TSLA
Current price of TSLA: ₹250
Enter quantity: 2
Investment in TSLA: ₹500

TOTAL INVESTMENT: ₹1400
```

## Future Improvements

* Add more stocks
* Add stock search functionality
* Use live stock prices
* Add charts
* Add portfolio profit/loss calculation
* Add database support

## Author

**Anjali Amrutkar**

This project was created as part of my Python learning and internship project work.
