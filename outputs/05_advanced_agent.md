# 05 – Advanced Agent: sample output

**Date:** 2026-12-21
**Script:** [`05_advanced_agent.py`](../05_advanced_agent.py)

## Input

| Setting | Value |
|---|---|
| Model | `openrouter:nvidia/nemotron-3.5-lightning:free` |
| Temperature | `0.3` |
| Reasoning | off |
| Tools | `get_weather`, `locate_user` |
| Context | `Context(user_id='ABC123')` → Cairo in the fake database |
| Response format | `ResponseFormat` (summary + 3 numbers) |
| Memory | `InMemorySaver`, threads `'1'` and `'2'` |

## Results

### Q1 (thread 1): "What is the weather like?" (no city given)

```
ResponseFormat(summary='Sunny with clear skies, temperature around 22°C (71°F), humidity 24%.',
               temperature_celsius=22.0, temperature_fahrenheit=71.0, humidity=24.0)
```

✅ The agent called `locate_user` → got `Cairo` from the context → called `get_weather('Cairo')` → filled the structured format.

### Q2 (thread 1, same conversation): "And is this usual?"

```
Sunny with clear skies, temperature around 22°C (71°F), humidity 24%.
Messages in memory: 12
```

### Q3 (thread 2, new conversation): "And is this usual?"

```
Current weather in Cairo: Sunny, 22°C (71°F), humidity 24%.
Messages in memory: 7
```

## What this shows

| Concept | Proof |
|---|---|
| Context | No city in the question, but the agent found Cairo from `user_id` |
| Structured output | `response['structured_response']` is a `ResponseFormat` object with real numbers (`22.0`) |
| Memory | Thread 1 had **12** messages (Q1 + Q2); thread 2 started fresh with **7** |

## ⚠️ Honest notes

- The small free model **didn't really answer "is this usual?"**. It repeated the weather, even with a system prompt telling it to answer the latest question. In the video, GPT-4.1-mini answered it properly. The memory **does** work (see the message counts); the model is just weak at follow-ups when forced into a weather format.
- Thread 2 still found Cairo because the **context** (`user_id`) is sent on every call. Memory and context are separate things.
- The `Deserializing unregistered type __main__.ResponseFormat` warning is harmless for now: LangGraph warns when it reloads a custom class from memory.
