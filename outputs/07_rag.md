# 07 – RAG: sample output

**Date:** 2026-12-22
**Script:** [`07_rag.py`](../07_rag.py)

## Input

| Setting | Value |
|---|---|
| Embedding model | `gemini-embedding-2` (Google, `GOOGLE_API_KEY`) |
| Vector store | `FAISS` (in memory) |
| Chat model | `openrouter:nvidia/nemotron-3.5-lightning:free`, reasoning off |
| Total time | ~13 s |

## Part 1: similarity search (most similar first)

| Rank | "Which programming tools are useful?" | "Tell me about snakes." |
|---|---|---|
| 1 | FastAPI is great for web backends. | Cobras are venomous reptiles. |
| 2 | Python makes it easy to build AI apps. | Lizards love to lie in the sun. |
| 3 | I write JavaScript every day. | Python makes it easy to build AI apps. ❌ |
| 4 | Cobras are venomous reptiles. | The python squeezed its prey in the jungle. |
| 5 | Lizards love to lie in the sun. | FastAPI is great for web backends. |
| 6 | The python squeezed its prey in the jungle. | I write JavaScript every day. |

- ✅ Programming query: all 3 programming sentences came first, and the snake "python" came last.
- ⚠️ Snake query: Python **the language** ranked just above python **the snake**. Embeddings are good, not perfect.

## Part 2: RAG agent

**Question:** Which three fruits does Omar like, and which three does he dislike?

| Step | Search the agent chose | Facts found |
|---|---|---|
| 1 | `Omar likes fruits` | mangoes, dates, figs |
| 2 | `Omar dislikes fruits` | bananas, grapefruit, raspberries |

**Answer:**
> Omar likes mangoes, dates, and figs. He dislikes bananas, grapefruit, and raspberries.

✅ Correct. The agent split the question into two searches by itself.

## Notes

- **Embedding** = text turned into a list of numbers. Similar meaning gives similar numbers.
- **Vector store** = stores those vectors and finds the closest ones.
- **Retriever** = a vector store wrapped as "give me the top `k` results".
- `similarity_search` always returns `k` results, even irrelevant ones. It ranks; it doesn't judge.
- `langchain-community` prints a `DeprecationWarning` because it has been sunset. It still works for this lesson.
