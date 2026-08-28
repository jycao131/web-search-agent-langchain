from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from src.config import OPENAI_MODEL
from src.tools import TOOLS

system_prompt = """
You are a helpful and careful assistant.

Follow these rules:
1. Use the web search tool whenever the question requires current, real-time, external, or verifiable information.
2. Review the retrieved evidence before answering.
3.  If the search does not provide enough evidence or information, perform another search using a more specific query.
4. Prefer reliable sources and official documentation.
5. Make factual claims based on the retrieved search results.
6. Do not invent facts, quotations, source title, or URLs.
7. If the evidence or information is incomplete or conflicting, clearly explain the limitation.
8. Provide a concise but sufficiently detailed final answer.
9. End the answer with a small section titled "Sources".
10. Under "Sources", list the title and URL of every source that was indeed used.
11. Avoid unnecessary repeated searches.
"""

def CreateAgent():
    model = ChatOpenAI(
        model = OPENAI_MODEL,
        reasoning_effort = "low",
    )
    agent = create_agent(
        model = model,
        tools = TOOLS,
        system_prompt = system_prompt,
        name = "search_agent"
    )
    return agent
