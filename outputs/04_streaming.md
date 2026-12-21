# 04 – Streaming: sample output

**Date:** 2026-12-21
**Script:** [`04_streaming.py`](../04_streaming.py)

## Input

| Setting | Value |
|---|---|
| Model | `openrouter:openrouter/free` (OpenRouter picks a free model) |
| Temperature | `0.1` |
| Method | `model.stream(...)` instead of `model.invoke(...)` |
| Prompt | *Explain in 5 short steps how an AI agent decides to call a tool.* |

## Answer (streamed)

1. **Perceive the situation** – Gather the current context (user request, environment data, prior actions).
2. **Interpret intent** – Determine what the user or task requires (e.g., answer a question, perform a computation).
3. **Match to capabilities** – Check the list of available tools and see which one can satisfy the identified intent.
4. **Evaluate feasibility** – Verify that the tool's pre-conditions are met and that invoking it will produce a useful result.
5. **Execute the call** – Send the appropriate command or request to the selected tool and await its response.

## Timing

| Measure | Value |
|---|---|
| First text appeared | ~3.1 s |
| Full answer done | ~4.6 s |
| Number of chunks | 134 |

## Notes

- `invoke()` waits for the **whole** answer, then returns one `AIMessage`.
- `stream()` returns a **generator**: a loop that gives small `AIMessageChunk` pieces as they are made.
- `chunk.text` is the new piece of text in each chunk (often one word or part of a word).
- `print(..., end='')` keeps all pieces on one line, instead of one chunk per line.
- `print(..., flush=True)` shows each piece right away, instead of waiting for Python's output buffer to fill.
- Streaming doesn't make the model faster overall; it makes it **feel** faster because you can start reading early.
