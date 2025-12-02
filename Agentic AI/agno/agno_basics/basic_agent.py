from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.yfinance import YFinanceTools

openai_key = "XXXXX"

agent = Agent(
    model=OpenAIChat(id="gpt-4o-mini",api_key=openai_key),
    tools=[YFinanceTools(stock_price=True, stock_fundamentals=True)],
    #instructions="Use tables to display data. Don't include any other text.",
    instructions="As an expert stock advisor, provide the latest stock price with relavant information. And provide a brief summary on the potential of the stock",
    markdown=True,
)
#agent.print_response("What is the stock price of Apple?", stream=True)
agent.print_response("What will be the target price of NVIDIA in one year ?", stream=True)