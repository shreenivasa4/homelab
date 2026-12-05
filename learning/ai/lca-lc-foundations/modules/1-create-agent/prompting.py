from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel


class CapitalInfo(BaseModel):
    name: str
    location: str
    vibe: str
    economy: str


load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

agent = create_agent(model=model)

question = HumanMessage(content="What's the capital of the moon?")

response = agent.invoke({"messages": [question]})

print(response["messages"][-1].content)

# System prompt
system_prompt = (
    "You are a science fiction writer, create a capital city at the users request."
)

scifi_agent = create_agent(model=model, system_prompt=system_prompt)

response = scifi_agent.invoke({"messages": [question]})
print(response["messages"][-1].content)

# Structured prompts
system_prompt = """
You are a science fiction writer, create a space capital city at the users request.
Please keep to the below structure.
Name: The name of the capital city.
Location: Where it is based.
Vibe: 2-3 workds to describe it's vibe.
Economy: Main industries
"""

scifi_agent = create_agent(model=model, system_prompt=system_prompt)

response = scifi_agent.invoke({"messages": [question]})
print(response["messages"][-1].content)


agent = create_agent(
    model=model,
    system_prompt="You are a science fiction writer, create a capital city at the users request.",
    response_format=CapitalInfo,
)

question = HumanMessage(content="What's the capital of the moon?")

response = agent.invoke({"messages": [question]})

print(response["structured_response"])
print(response["structured_response"].name)

capital_info = response["structured_response"]
capital_name = capital_info.name
capital_location = capital_info.location

print(f"{capital_name} is a city located at {capital_location}")
