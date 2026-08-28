import os
from dotenv import load_dotenv

load_dotenv()

if not os.getenv("OPENAI_API_KEY"):
    raise RuntimeError("Missing OPENAI_API_KEY, add it to .env")
if not os.getenv("TAVILY_API_KEY"):
    raise RuntimeError("Missing TAVILY_API_KEY, add it to .env")

OPENAI_MODEL = os.getenv("OPENAI_MODEL")
SEARCH_MAX_RESULTS = int(os.getenv("SEARCH_MAX_RESULTS"))