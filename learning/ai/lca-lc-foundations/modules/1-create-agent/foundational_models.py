from pprint import pprint

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain.messages import AIMessage, HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

# Initialising and invoking a model
model = init_chat_model(
    # model="google_genai:gemini-4-hydrogen",
    model="google_genai:gemini-3.5-flash-lite"
    # use_responses_api=True
)

response = model.invoke("What's the capital of the Moon?")
# print(response)
# print(response.content)
pprint(response.response_metadata)

# Customising your model
model = init_chat_model(
    # model="google_genai:gemini-4-hydrogen",
    model="google_genai:gemini-3.5-flash-lite",
    # use_responses_api=True,
    temperature=1.0,
)

response = model.invoke("What's the capital of the Moon?")
print(response.content)

# Model providers
# model = init_chat_model(
#     model="claude-sonnet-4-6"
# )

# response = model.invoke("What's the capital of the Moon?")
# print(response.content)

model = ChatGoogleGenerativeAI(
    # model="gemini-4-hydrogen"
    model="gemini-3.5-flash-lite"
)

response = model.invoke("What's the capital of the Moon?")
print(response.content)

# Intialising and invoking an agent
agent = create_agent(model=model)

# agent = create_agent(
#     model="claude-sonnet-4-6"
# )
#
# agent = create_agent(
#     model="gpt-5-nano"
# )

response = agent.invoke(
    {"messages": [HumanMessage(content="What's the capital of the Moon?")]}
)

# pprint(response)
pprint(response["messages"][-1].content)

response = agent.invoke(
    {
        "messages": [
            HumanMessage(content="What's the capital of the Moon?"),
            AIMessage(content="The capital of the Moon is Luna City."),
            HumanMessage(content="Interesting, tell me more about Luna City."),
        ]
    }
)

pprint(response)

# Streaming Output
for token, metadata in agent.stream(
    {
        "messages": [
            HumanMessage(content="Tell me about Luna City, the capital of the Moon")
        ]
    },
    stream_mode="messages",
):
    # token is a message chunk with token context
    # metadata contains which node produced the token

    # Check if there's actual content
    if token.content:
        print(token.content, end="", flush=True)  # Print token
