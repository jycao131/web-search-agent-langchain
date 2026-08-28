# Search Agent with LangChain

A command-line AI agent that uses OpenAI and Tavily to answer questions with web search.

## Setup

Install the dependencies:

```bash
uv sync
```

Create a `.env` file:

```env
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=your_model_name
TAVILY_API_KEY=your_tavily_api_key
SEARCH_MAX_RESULTS=3
```
Change `SEARCH_MAX_RESULTS` to control how many results are returned for each web search.

## Run

```bash
uv run python main.py
```

Type `quit` to exit.
