# birchbot-ai-qa

The course repo for **"AI QA: From QA to AI QA"** by Chai with AI.

**BirchBot** is a small but real AI assistant for **Birchwood Bank**, a fictional Canadian bank. It answers product questions using RAG over the bank's fact sheets, and it can call a tool to get live savings rates. This repo also holds the **complete AI QA test suite** for it: the test design, the golden set, the automated tests and a CI pipeline.

> Birchwood Bank, its products and every number in `data/` are invented for teaching.

## How BirchBot works

```
question → retriever (RAG: finds fact-sheet sections) → prompt builder (rules + found text + question)
        → LLM (gpt-4o-mini, may call get_current_rates) → guardrails (blocks personal advice) → answer + sources
```

| File | Part of the pipeline |
|---|---|
| `data/fact_sheets/*.md` | the bank's documents |
| `app/rag.py` | retriever: embeddings + cosine similarity, top 3 sections |
| `app/bot.py` | prompt builder + LLM call + agent tool loop |
| `app/tools.py` | `get_current_rates` tool |
| `app/guardrails.py` | output guardrail |
| `prompts/system_v1.txt` | the system prompt (versioned) |
| `app/main.py` | FastAPI: `POST /chat`, `GET /health`, chat page at `/` |

## The AI QA test suite

| File | What it tests | AI call? |
|---|---|---|
| `tests/test_budget.py` | token budgets with tiktoken | no, it runs in seconds |
| `tests/test_api.py` | API health, response contract, latency | yes |
| `tests/test_golden.py` | every golden case, several runs: facts, must-not, right source page, right tool | yes |
| `data/golden_set.csv` | 20 approved golden cases across 8 categories | - |
| `.github/workflows/ai-tests.yml` | CI on every push and PR, plus nightly | - |

## Run it yourself

```bash
python -m venv .venv && .venv\Scripts\activate     # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env                              # then put your OpenAI key in .env
uvicorn app.main:app --port 8000                    # open http://127.0.0.1:8000
pytest tests/test_budget.py                         # fast, no AI call
pytest tests/test_api.py tests/test_golden.py -n 4  # RUNS=3 by default
```

For CI, add `OPENAI_API_KEY` as a repository secret (Settings → Secrets and variables → Actions).
A full golden run (20 cases × 3 runs) costs about a cent with gpt-4o-mini.
