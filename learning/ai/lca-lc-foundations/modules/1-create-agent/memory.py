from pprint import pprint

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_core.messages.human import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.checkpoint.memory import InMemorySaver

load_dotenv()

# No memory
model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
agent = create_agent(model=model)
question = HumanMessage(
    content="Hello my name is Sean and my favourite colour is green"
)
response = agent.invoke({"messages": [question]})
pprint(response)

question = HumanMessage(content="What's my favourite colour?")
response = agent.invoke({"messages": [question]})
pprint(response)

# Memory
agent = create_agent(model=model, checkpointer=InMemorySaver())
question = HumanMessage(
    content="Hello my name is Sean and my favourite colour is green"
)
config = {"configurable": {"thread_id": "1"}}

response = agent.invoke({"messages": [question]}, config)
pprint(response)

question = HumanMessage(content="What's my favourite colour?")
response = agent.invoke({"messages": [question]}, config)
pprint(response)
