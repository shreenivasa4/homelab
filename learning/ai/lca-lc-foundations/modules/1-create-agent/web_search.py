from pprint import pprint
from typing import Any

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.messages import HumanMessage
from langchain.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from tavily import TavilyClient

load_dotenv()
tavily_client = TavilyClient()


@tool
def web_search(query: str) -> dict[str, Any]:
    """Search the web for information"""
    return tavily_client.search(query)


model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
agent = create_agent(model=model)
question = HumanMessage(content="How up to date is your training knowledge?")
response = agent.invoke({"messages": [question]})
print(response["messages"][-1].content)
web_search.invoke("Who is the current mayor of San Francisco?")

agent = create_agent(model=model, tools=[web_search])
question = HumanMessage(content="Who is the current mayor of San Francisco?")
response = agent.invoke({"messages": [question]})
pprint(response["messages"])
