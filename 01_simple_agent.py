"""01 - Simple Agent (6:26): create_agent + get_weather tool."""

import requests
from dotenv import load_dotenv

from langchain.agents import create_agent
from langchain.tools import tool


load_dotenv()

@tool('get_weather', description="Return current weather information for a given city.", return_direct=False)
def get_weather(city: str):
    response = requests.get(f'https://wttr.in/{city}?format=j1')
    return response.json()

agent = create_agent(
    # Free OpenRouter model that supports tools. Paid option: 'openrouter:openai/gpt-4.1-mini'
    model='openrouter:nvidia/nemotron-3.5-lightning:free',
    tools=[get_weather],
    system_prompt='You are a helpful weather assistant. Use the get_weather tool to look up real-time weather and reply concisely.'
)


response = agent.invoke({
    'messages': [
        {'role': 'user', 'content': 'What is the weather like in Cairo?'}
    ]
})

print(response['messages'][-1].content)
