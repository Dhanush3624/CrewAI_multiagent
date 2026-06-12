# crew.py
from crewai import Crew

from tasks.analyst_tast import get_stock_analyast      # ✅ fixed: analyst_tast → analyst_task
from tasks.trader_tsk import get_stock_decision       # ✅ fixed: trader_tsk → trader_task
from agents.analyst_agent import analyst_agent
from agents.trader_agent import trader_agent

stock_crew = Crew(
    agents=[analyst_agent, trader_agent],
    tasks=[get_stock_analyast, get_stock_decision],
    verbose=True
)