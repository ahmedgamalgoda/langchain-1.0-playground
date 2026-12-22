# 09 – Dynamic Model: sample output

**Date:** 2026-12-22
**Script:** [`09_dynamic_model.py`](../09_dynamic_model.py)

## Input

| Setting | Value |
|---|---|
| Basic model | `openrouter:nvidia/nemotron-3.5-lightning:free` |
| Advanced model | `openrouter:nvidia/nemotron-3-ultra-550b-a55b:free` |
| Rule | More than 3 messages → advanced, otherwise basic |
| Total time | ~5 s for both calls |

## Results

| Messages | Model that answered | Last question | Answer |
|---|---|---|---|
| 2 | `nemotron-3.5-lightning` (basic) | What is a list? | A list is an ordered, mutable collection of items that can hold different data types, defined by square brackets `[]`. |
| 4 | `nemotron-3-ultra-550b-a55b` (advanced) | And how is a tuple different from it? | A tuple is an ordered collection of items that you cannot change. |

✅ The model switched when the chat passed 3 messages.

## Notes

- `@wrap_model_call` gives you the `request` **and** a `handler`. Nothing is sent until you call `handler(request)`.
- `request.override(model=...)` returns a changed copy. The video uses `request.model = ...`, which is now deprecated.
- `response_metadata['model_name']` shows which model really answered.
- The system message counts as a message too, so a first question is already 2 messages.
