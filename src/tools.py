from langchain_tavily import TavilySearch
from src.config import SEARCH_MAX_RESULTS

web_search = TavilySearch(
    max_results = SEARCH_MAX_RESULTS,
    topic = "general",
    search_depth = "basic",
)

TOOLS = [web_search]