"""07 - RAG (29:27): embeddings + vector store."""

from dotenv import load_dotenv

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain_community.vectorstores import FAISS
from langchain_core.tools import create_retriever_tool
from langchain_google_genai import GoogleGenerativeAIEmbeddings

load_dotenv()

# Turns text into a list of numbers (a vector). Similar meaning = similar numbers.
embeddings = GoogleGenerativeAIEmbeddings(model='gemini-embedding-2')


# --- PART 1: similarity search (no chat model yet) ---
# "Python" is a language AND a snake. Can the embeddings tell them apart?
texts = [
    'Python makes it easy to build AI apps.',
    'The python squeezed its prey in the jungle.',
    'I write JavaScript every day.',
    'Cobras are venomous reptiles.',
    'FastAPI is great for web backends.',
    'Lizards love to lie in the sun.',
]

vector_store = FAISS.from_texts(texts, embedding=embeddings)

for query in ['Which programming tools are useful?', 'Tell me about snakes.']:
    print(f'\nQuery: {query}')
    for doc in vector_store.similarity_search(query, k=len(texts)):  # most similar first
        print('  -', doc.page_content)


# --- PART 2: RAG agent (the agent searches the vector store by itself) ---
facts = [
    'Ahmed loves mangoes.',
    'Ahmed enjoys dates.',
    'Ahmed thinks figs taste very good.',
    'Ahmed hates bananas.',
    'Ahmed dislikes raspberries.',
    'Ahmed despises grapefruit.',
    'Ahmed loves Linux.',
    'Ahmed hates slow laptops.',
]

knowledge_base = FAISS.from_texts(facts, embedding=embeddings)

# retriever = "give me the 3 most similar facts"; the tool lets the agent call it
retriever = knowledge_base.as_retriever(search_kwargs={'k': 3})
retriever_tool = create_retriever_tool(
    retriever,
    name='kb_search',
    description='Search the knowledge base for facts about Ahmed, such as what he likes and dislikes.',
)

agent = create_agent(
    model=init_chat_model(
        'openrouter:nvidia/nemotron-3.5-lightning:free',
        temperature=0.1,
        reasoning={'enabled': False},
    ),
    tools=[retriever_tool],
    system_prompt=(
        'You answer questions about Ahmed. Always use the kb_search tool first, then answer concisely '
        'using only the facts it returns. If a question has several parts, search once for each part.'
    ),
)

response = agent.invoke({
    'messages': [
        {'role': 'user', 'content': 'Which three fruits does Ahmed like, and which three does he dislike?'}
    ]
})

print('\n--- Agent steps ---')
for message in response['messages']:
    for call in getattr(message, 'tool_calls', []):  # only AI messages have tool_calls
        print('Search:', call['args'])
    if message.type == 'tool':
        print('Found :', message.text.replace('\n\n', ' | '))

print('\nAnswer:', response['messages'][-1].text)
