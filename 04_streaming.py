"""04 - Streaming (15:04): stream responses."""

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

model = init_chat_model(
    model='openrouter:openrouter/free',
    temperature=0.1,
)

# stream() gives the answer piece by piece (chunks) instead of waiting for the whole thing
for chunk in model.stream('Explain in 5 short steps how an AI agent decides to call a tool.'):
    print(chunk.text, end='', flush=True)  # end='' = stay on the same line, flush=True = show it now

print()  # final newline so the terminal prompt starts on a new line