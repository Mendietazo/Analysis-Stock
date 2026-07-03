import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
from src.config import PROCESSED_DIR

def get_stock(ticker, start = datetime.today() - timedelta(15*365), end = datetime.today()):
    """
    Download historical data from Yahoo Finance and return a data frame with only the closing price of the shares each day.

    Parameters
    ----------
    ticker : str
        Stock ticker symbol (e.g., 'AAPL', 'TTWO').
    start : str
        Start date in YYYY-MM-DD format.
    end : str
        End date in YYYY-MM-DD format.

    Returns
    -------
    pandas.DataFrame
        Historical stock data with Date and Close columns
    """
    stock_data = yf.download(ticker, start=start, end=end, interval = '1d')
    if stock_data.empty:
        print(f"No se encontraron datos para {ticker}")
        exit()
    stock_data = stock_data.xs('Close', axis = 1,level = 0)
    return(stock_data)
    #stock_data.to_csv("../data/processed/stock_data.csv")

def save_stock(df, ticker):
    folder = PROCESSED_DIR/"stocks"
    folder.mkdir(parents=True, exist_ok=True)
    df.to_csv(folder / f"{ticker}.csv", index=True)