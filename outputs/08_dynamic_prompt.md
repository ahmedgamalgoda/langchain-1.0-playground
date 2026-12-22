# 08 – Dynamic Prompt: sample output

**Date:** 2026-12-22
**Script:** [`08_dynamic_prompt.py`](../08_dynamic_prompt.py)

## Input

| Setting | Value |
|---|---|
| Model | `openrouter:nvidia/nemotron-3.5-lightning:free`, reasoning off |
| Temperature | `0.1` |
| Question (same every time) | *Explain what RAG is in AI.* |
| What changes | `Context(user_role=...)` |
| Total time | ~6 s for all 3 calls |

## Answers

**`expert`**
> Retrieval-Augmented Generation (RAG) is an AI framework that combines a retriever and a generator. It first retrieves relevant external documents or data from a knowledge base to augment the input prompt, then passes this enriched context to a large language model (LLM) to generate more accurate, up-to-date, and grounded responses. This approach mitigates LLM hallucinations and allows for dynamic knowledge integration without retraining the model.

**`beginner`**
> RAG stands for Retrieval-Augmented Generation. It combines a search system with a language model to find and use real information from a database, rather than relying only on the model's internal training data. This helps the AI provide more accurate and up-to-date answers.

**`child`**
> Imagine a robot that knows a lot of facts from books, but also has a magic notebook. When you ask it a question, it first checks its notebook for the newest or most specific info, then uses what it knows to give you a smart answer. That's RAG—it mixes a smart brain with a searchable memory to be more helpful!

## Notes

- **Middleware** = code that runs between your request and the model's response.
- `@dynamic_prompt` turns a function into middleware. The string it returns becomes the system prompt.
- It runs before **every** model call, so the prompt can change each time.
- Pass it with `middleware=[user_role_prompt]`, not `tools=[...]`. The model doesn't choose to call it; it always runs.
