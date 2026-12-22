# LangChain 1.0 Agents Crash Course

Personal playground and notes for following along with the LangChain 1.0 Agents Crash Course.

## Setup

1. Copy `.env.example` to `.env` (already created) and add your API keys.
2. Install dependencies (from `uv.lock`):
   ```bash
   uv sync
   ```
3. Run any script with:
   ```bash
   uv run 01_simple_agent.py
   ```

## Progress Checklist

- [ ] `01_simple_agent.py` (6:26) — `create_agent` + `get_weather` tool
- [x] `02_model_only.py` (11:45) — `init_chat_model` · [sample output](outputs/02_model_only.md)
- [x] `03_conversation.py` (13:40) — Message history · [sample output](outputs/03_conversation.md)
- [x] `04_streaming.py` (15:04) — Stream responses · [sample output](outputs/04_streaming.md)
- [x] `05_advanced_agent.py` (16:00) — Context + memory + structured output · [sample output](outputs/05_advanced_agent.md)
- [x] `06_multimodal.py` (25:53) — Image input (`assets/sample_image_small.jpg`) · [sample output](outputs/06_multimodal.md)
- [x] `07_rag.py` (29:27) — Embeddings + vector store · [sample output](outputs/07_rag.md)
- [x] `08_dynamic_prompt.py` (38:04) — Dynamic prompts · [sample output](outputs/08_dynamic_prompt.md)
- [x] `09_dynamic_model.py` (43:21) — Dynamic model selection · [sample output](outputs/09_dynamic_model.md)
- [ ] `10_custom_middleware.py` (47:14) — Custom middleware
- [ ] `11_builtin_middleware.py` (50:14) — Built-in middleware (summarization, HITL, etc.)

## Notes

<!-- Add your course notes here -->
