"""02 - Model Only (11:45): init_chat_model."""

from langchain.chat_models import init_chat_model
from dotenv import load_dotenv

load_dotenv()

model = init_chat_model(
    model='openrouter:nvidia/nemotron-3.5-lightning:free',
    temperature=0.1,             # 0 = focused and repeatable, 1 = creative and random
    reasoning={'enabled': False}, # skip hidden "thinking" tokens: ~24s -> ~1s for simple questions
)

response = model.invoke('Explain what LangChain is in 3 short bullet points for a Python developer.')

print(response)
print(response.content)