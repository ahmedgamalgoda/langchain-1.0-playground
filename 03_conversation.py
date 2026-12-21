"""03 - Conversation (13:40): message history."""

from dotenv import load_dotenv

from langchain.chat_models import init_chat_model
from langchain.messages import HumanMessage, AIMessage, SystemMessage

load_dotenv()

model = init_chat_model(
    model='openrouter:openrouter/free',  # OpenRouter picks a free model for each request
    temperature=0.1,                     # 0 = focused and repeatable, 1 = creative and random
)

conversation = [
    SystemMessage('You are a helpful assistant for questions about Python and AI tools. Answer briefly.'),
    HumanMessage('What is LangChain?'),
    AIMessage('LangChain is a Python framework for building apps and agents powered by large language models.'),
    HumanMessage('Who created it, and when was it first released?'),  # "it" only makes sense with the history above
]

response = model.invoke(conversation)

print(response)
print(response.content)