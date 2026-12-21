"""01 - Simple Agent (6:26): create_agent + get_weather tool."""

import requests
from dotenv import load_dotenv

from langchain.agents import create_agent
from langchain.tools import tool


load_dotenv()

@tool('get_weather', description="", return_direct=False)
def get_weather(city: str):
    response = requests.get(f'https://wttr.in/{city}?formate=j1')
    return response.json()

agent = create_agent(
    model = '',
    tools= [get_weather],
    system_prompt=''
)


response = agent.invoke({
    'messages': [
        {'role': 'user', 'content': ''}
    ]
})