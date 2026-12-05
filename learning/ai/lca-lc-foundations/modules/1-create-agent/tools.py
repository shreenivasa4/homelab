from pprint import pprint

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.messages import HumanMessage
from langchain.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()


@tool
def square_root(x: float) -> float:
    """Calculate the sqaure root of the number."""
    return x**0.5


square_root.invoke({"x": 467})

# Adding to the agents
model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
agent = create_agent(
    model=model,
    tools=[square_root],
    system_prompt="You are an arithmetic wizard. Use your tools to calculate the square root and square of any number.",
)

question = HumanMessage(content="What is the square root of 467?")
response = agent.invoke({"messages": [question]})

print(response["messages"][-1].content)

pprint(response["messages"])
pprint(response["messages"][1].tool_calls)
