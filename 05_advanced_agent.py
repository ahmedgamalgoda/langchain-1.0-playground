"""05 - Advanced Agent (16:00): context + memory + structured output."""

import requests
from dataclasses import dataclass
from dotenv import load_dotenv

from langchain.agents import create_agent
from langchain.tools import tool, ToolRuntime
from langchain.chat_models import init_chat_model
from langgraph.checkpoint.memory import InMemorySaver

load_dotenv()


# --- 1. CONTEXT: extra info we give the agent that is NOT part of the chat ---
@dataclass
class Context:
    user_id: str


# --- 2. STRUCTURED OUTPUT: the exact shape the final answer must have ---
@dataclass
class ResponseFormat:
    summary: str
    temperature_celsius: float
    temperature_fahrenheit: float
    humidity: float


# --- 3. TOOLS ---
@tool('get_weather', description='Return current weather information for a given city.', return_direct=False)
def get_weather(city: str):
    response = requests.get(f'https://wttr.in/{city}?format=j1', timeout=10)
    return response.json()


@tool('locate_user', description="Look up the user's city based on the context.")
def locate_user(runtime: ToolRuntime[Context]):
    # A fake "database": user_id -> city
    match runtime.context.user_id:
        case 'ABC123':
            return 'Cairo'
        case 'XYZ456':
            return 'London'
        case 'HJKL111':
            return 'Paris'
        case _:  # _ means "anything else"
            return 'Unknown'


# --- 4. MODEL + MEMORY ---
model = init_chat_model(
    'openrouter:nvidia/nemotron-3.5-lightning:free',
    temperature=0.3,
    reasoning={'enabled': False},
)

checkpointer = InMemorySaver()  # remembers each conversation (thread) while the script runs


# --- 5. AGENT: everything combined ---
agent = create_agent(
    model=model,
    tools=[get_weather, locate_user],
    system_prompt=(
        'You are a helpful weather assistant. Use the get_weather tool to look up real-time weather and reply concisely. '
        "Always answer the user's latest question in the summary field."
    ),
    context_schema=Context,
    response_format=ResponseFormat,
    checkpointer=checkpointer,
)


# --- 6. RUN IT ---
config = {'configurable': {'thread_id': '1'}}  # thread_id = which conversation this belongs to

# Question 1: no city given, so the agent must use locate_user + the context
response = agent.invoke(
    {'messages': [{'role': 'user', 'content': 'What is the weather like?'}]},
    config=config,
    context=Context(user_id='ABC123'),
)

print(response['structured_response'])
print(response['structured_response'].summary)
print(response['structured_response'].temperature_celsius)

# Question 2: SAME thread, so the agent remembers question 1
response = agent.invoke(
    {'messages': [{'role': 'user', 'content': 'And is this usual?'}]},
    config=config,
    context=Context(user_id='ABC123'),
)
print('\nSame thread:', response['structured_response'].summary)
print('Messages in memory:', len(response['messages']))  # includes question 1 + its tool calls

# Question 3: NEW thread, so the agent has no memory of the above
response = agent.invoke(
    {'messages': [{'role': 'user', 'content': 'And is this usual?'}]},
    config={'configurable': {'thread_id': '2'}},
    context=Context(user_id='ABC123'),
)
print('\nNew thread:', response['structured_response'].summary)
print('Messages in memory:', len(response['messages']))  # starts fresh
