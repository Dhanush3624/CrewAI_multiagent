from crewai import Task

from agents.trader_agent import trader_agent

get_stock_decision = Task(
    description=(
        "Based on the live stock data for {stock}, use the live stock information tool to fetch "
        "the current price, daily change, and percentage movement. Analyze the momentum and "
        "volume signals to make a confident trading decision. Determine whether the stock "
        "is worth buying, should be sold, or is better left alone for now."
    ),
    expected_output=(
        "A structured trading recommendation:\n"
        "- Stock Symbol\n"
        "- Current Price\n"
        "- Daily Change & Percentage\n"
        "- Decision: BUY / SELL / HOLD\n"
        "- Reason: 2-3 sentence justification based on the data"
    ),
    agent=trader_agent
)