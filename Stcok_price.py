import yfinance as yf
from crewai.tools import tool

@tool("Live stock information tool")
def get_stock_price(stock_symbol : str) -> str:
    """
    Retrieves the latest stock price and other relevant info for a given stock symbol using yahoo Finance

    parameters:
        stock_symbol (str): the ticker symbol of the stock (eg:AAPI,ISAI,MSFT)

    Return:
        str: A summary of the stock's current price ,daily change, and other ke data.
    """

    stock = yf.Ticker(stock_symbol)
    info = stock.info

    current_price = info.get("currentPrice")
    change = info.get("regularMarketChange")
    change_percent = info.get("regularMarketChangePercent")
    currency = info.get("currency","USD")

    if current_price is None:
        return f"Could not fetch Price for {stock_symbol}. please check the symbol"
    return(
        f"stock: {stock_symbol.upper()}\n"
        f"Price: {current_price} {currency}\n"
        f"Change: {change} ({round(change_percent,2)}%)"
    )

    

