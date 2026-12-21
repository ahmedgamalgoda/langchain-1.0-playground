"""05 - Advanced Agent (16:00): context + memory + structured output."""

import requests
from dataclasses import dataclass
from dotenv import load_dotenv

from langchain.agents import create_agent
from langchain.tools import tool, ToolRuntime
from langchain.chat_models import init_chat_model
from langgraph.checkpoint.memory import InMemorySaver

load_dotenv()

@dataclass
class Context:
    user_id: str

@dataclass
class ResponseFormat:
    summary: str
    temprature_celsius: float
    temprature_fahrenheit: float
    humidity: float

@tool('get_weather', description="Return current weather information for a given city.", return_direct=False)
def get_weather(city: str):
    response = requests.get(f'https://wttr.in/{city}?format=j1')
    return response.json()

@tool('locate_user', description='')
def locate_user(runtime: ToolRuntime[Context]):
    match runtime.context.user_id:
        case ''

agent = create_agent(
    model='openrouter:openrouter/free',
    tools=[get_weather, locate_user],
    system_prompt='You are a helpful weather assistant. Use the get_weather tool to look up real-time weather and reply concisely.'
)


response = agent.invoke({
    'messages': [
        {'role': 'user', 'content': 'What is the weather like in Cairo?'}
    ]
})

print(response['messages'][-1].content)