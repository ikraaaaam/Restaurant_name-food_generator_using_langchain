# Restaurant Name & Food Generator (LangChain)

A simple LLM project that suggests a fancy restaurant name for a given cuisine — and then recommends matching food items for that restaurant. Built with LangChain and OpenAI, with a Streamlit web interface.

## How it works

Pick a cuisine in the sidebar (Indian, Italian, Mexican, Arabic or American) and two chained LLM calls run in sequence:

1. **Name chain** — suggests a fancy restaurant name for that cuisine.
2. **Menu chain** — suggests menu items for the generated restaurant name, returned as a comma-separated list.

The chains are wired together with LangChain Expression Language (LCEL) (`langchain_helper.py`), using ChatOpenAI (`gpt-4o-mini`) with temperature 0.7.

## Run it

Requires Python 3.11+.

```bash
pip install -r requirements.txt
cp .env.example .env   # then put your own OpenAI API key in .env
streamlit run main.py
```

You need an OpenAI API key: put it in `.env` as `OPENAI_API_KEY`. Never commit a real key (`.env` is gitignored). The app cannot run without a key — the LLM calls need it.

## Files

- `main.py` — Streamlit app: cuisine picker, name + menu display.
- `langchain_helper.py` — the two LCEL chains (name, then menu items).
- `.env.example` — template for your local `.env` with your OpenAI API key.
