"""04 - Streaming (15:04): stream responses."""

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

model = init_chat_model(
    model = 'openrouter:openrouter/free',
    temprature = 0.1
)

for chunk in model.stream(''):
    print(chunk.text, end='', flush=True)