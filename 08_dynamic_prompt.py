"""08 - Dynamic Prompt (38:04)."""

from dataclasses import dataclass
from dotenv import load_dotenv

from langchain.agents import create_agent
from langchain.agents.middleware import ModelRequest, dynamic_prompt
from langchain.chat_models import init_chat_model

load_dotenv()


@dataclass
class Context:
    user_role: str


# Middleware: runs before every model call and returns the system prompt to use
@dynamic_prompt
def user_role_prompt(request: ModelRequest) -> str:
    user_role = request.runtime.context.user_role

    base_prompt = 'You are a helpful and very concise assistant. Answer in at most 3 sentences.'

    match user_role:
        case 'expert':
            return f'{base_prompt} Give detailed, technical answers.'
        case 'beginner':
            return f'{base_prompt} Keep your explanations simple and basic.'
        case 'child':
            return f'{base_prompt} Explain everything as if you were talking to a 5-year-old.'
        case _:  # any other role
            return base_prompt


agent = create_agent(
    model=init_chat_model(
        'openrouter:nvidia/nemotron-3.5-lightning:free',
        temperature=0.1,
        reasoning={'enabled': False},
    ),
    middleware=[user_role_prompt],  # replaces system_prompt='...'
    context_schema=Context,
)

# Same agent, same question: only the role changes
for role in ['expert', 'beginner', 'child']:
    response = agent.invoke(
        {'messages': [{'role': 'user', 'content': 'Explain what RAG is in AI.'}]},
        context=Context(user_role=role),
    )
    print(f'\n--- {role} ---')
    print(response['messages'][-1].text)
