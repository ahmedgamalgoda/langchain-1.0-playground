# 02 – Model Only: sample output

**Date:** 2026-12-21
**Script:** [`02_model_only.py`](../02_model_only.py)

## Input

| Setting | Value |
|---|---|
| Model | `openrouter:nvidia/nemotron-3.5-lightning:free` |
| Temperature | `0.1` |
| Reasoning | off (`{'enabled': False}`) |
| Prompt | *Explain what LangChain is in 3 short bullet points for a Python developer.* |

## Answer (`response.content`)

- **Modular Framework:** LangChain is a Python library designed to build applications powered by Large Language Models (LLMs) by chaining together components like prompts, tools, and data sources.
- **Chainable Logic:** It enables "chains" where the output of one LLM call or tool becomes the input for the next, allowing for complex workflows (e.g., retrieval-augmented generation) without manual orchestration.
- **Abstraction & Integration:** It provides a unified interface to connect LLMs with external APIs, databases, and agents, abstracting away the underlying API calls and state management.

## Metadata (the rest of `response`)

| Field | Value | Meaning |
|---|---|---|
| Type | `AIMessage` | One message from the AI |
| `finish_reason` | `stop` | The model finished normally (not cut off) |
| `model_provider` | `openrouter` | Who served the request |
| `cost` | `0.0` | Free model |
| Input tokens | 33 | Size of the prompt |
| Output tokens | 130 | Size of the answer |
| Reasoning tokens | 0 | Reasoning off, so there was no hidden "thinking" |
| `tool_calls` | `[]` | No tools (plain model, not an agent) |

## Notes

- `print(response)` shows everything above; `print(response.content)` shows only the answer.
- With reasoning on, the same model took ~24 s and used ~1,000 hidden tokens; with it off, ~1 s.
