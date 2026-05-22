from langchain_community.tools import WikipediaQueryRun, DuckDuckGoSearchRun, WolframAlphaQueryRun
from langchain_community.utilities.wikipedia import WikipediaAPIWrapper
from langchain_core.tools import tool
from datetime import datetime


@tool
def save_tool(data: str, filename: str = "research_output.txt") -> str:
    """Saves structured research data to a text file."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    formatted_text = f"--- Research Output ---\nTimestamp: {timestamp}\n\n{data}\n\n"

    with open(filename, "a", encoding="utf-8") as f:
        f.write(formatted_text)

    return f"Data successfully saved to {filename}"

_search = DuckDuckGoSearchRun()
_wiki = WikipediaQueryRun(api_wrapper=WikipediaAPIWrapper())

@tool
def search_tool(query: str) -> str:
    """Search the web for information."""
    return _search.run(query)

@tool
def wiki_tool(query: str) -> str:
    """Search Wikipedia for information."""
    try:
        return _wiki.run(query)
    except Exception as e:
        return f"Wikipedia search failed: {e}"
    


