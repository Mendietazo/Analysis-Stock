import yfinance as yf
from datetime import datetime, timedelta
from stock_analysis.config import PROCESSED_DIR
import pandas as pd


def get_stock(
    ticker,
    start=datetime.today() - timedelta(15 * 365),
    end=datetime.today(),
    update=True,
):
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
    update : bool
        Activate to make less request to yfinance

    Returns
    -------
    pandas.DataFrame
        Historical stock data with Date and Close columns
    """
    if update:
        file = PROCESSED_DIR / "stocks" / f"{ticker}.csv"
        if file.exists():
            stock_data = pd.read_csv(file, index_col="Date", parse_dates=["Date"])
            start_date = stock_data.index.max() - timedelta(days=5)
            new_stock_data = yf.download(
                ticker, start=start_date, end=end, interval="1d"
            )
            new_stock_data = new_stock_data.xs("Close", axis=1, level=0)
            stock_data = pd.concat([stock_data, new_stock_data])
            stock_data = stock_data[~stock_data.index.duplicated(keep="last")]
        else:
            print("El archivo no existe, se creará uno nuevo")
            stock_data = yf.download(ticker, start=start, end=end, interval="1d")
            if stock_data.empty:
                print(f"No se encontraron datos para {ticker}")
                exit()
            stock_data = stock_data.xs("Close", axis=1, level=0)
    else:
        stock_data = yf.download(ticker, start=start, end=end, interval="1d")
        if stock_data.empty:
            print(f"No se encontraron datos para {ticker}")
            exit()
        stock_data = stock_data.xs("Close", axis=1, level=0)
    stock_data['day_no'] = (stock_data.index - stock_data.index[0]).days
    stock_data = stock_data[stock_data[ticker].isna() == False]
    return stock_data


def get_currency(currency_name, currency_ticker):
    currency_price = yf.Ticker(currency_ticker).history(period="1d")["Close"].iloc[0]
    currency_df = pd.DataFrame({currency_name: [currency_price]})
    return currency_df


def save_stock(df, ticker):
    folder = PROCESSED_DIR / "stocks"
    folder.mkdir(parents=True, exist_ok=True)
    df.to_csv(folder / f"{ticker}.csv", index=True)


def save_currency(df, currency_name):
    folder = PROCESSED_DIR / "currencies"
    folder.mkdir(parents=True, exist_ok=True)
    df.to_parquet(folder / f"{currency_name}.parquet", index=True)
