"""09 - Dynamic Model (43:21)."""

from dotenv import load_dotenv

from langchain.agents import create_agent
from langchain.agents.middleware import ModelRequest, ModelResponse, wrap_model_call
from langchain.chat_models import init_chat_model
from langchain.messages import SystemMessage, AIMessage, HumanMessage

load_dotenv()

# Small and fast for short chats, big and stronger for longer ones
basic_model = init_chat_model(
    'openrouter:nvidia/nemotron-3.5-lightning:free',
    temperature=0.1,
    reasoning={'enabled': False},
)
advanced_model = init_chat_model(
    'openrouter:nvidia/nemotron-3-ultra-550b-a55b:free',
    temperature=0.1,
    reasoning={'enabled': False},
)


# Middleware: wraps around every model call, so it can change the request first
@wrap_model_call
def dynamic_model_selection(request: ModelRequest, handler) -> ModelResponse:
    message_count = len(request.state['messages'])

    if message_count > 3:
        model = advanced_model
    else:
        model = basic_model

    # override() makes a copy of the request with the new model; handler() sends it
    return handler(request.override(model=model))


agent = create_agent(model=basic_model, middleware=[dynamic_model_selection])

short_chat = [
    SystemMessage('You are a helpful Python teacher. Answer in one sentence.'),
    HumanMessage('What is a list?'),
]

long_chat = short_chat + [
    AIMessage('A list is an ordered collection of items that you can change.'),
    HumanMessage('And how is a tuple different from it?'),
]

for chat in [short_chat, long_chat]:
    response = agent.invoke({'messages': chat})
    answer = response['messages'][-1]
    print(f'\n--- {len(chat)} messages ---')
    print('Model :', answer.response_metadata['model_name'])
    print('Answer:', answer.text)
