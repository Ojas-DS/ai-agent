from langchain_tavily import TavilySearch
from langchain_core.tools import tool
from dotenv import load_dotenv

load_dotenv()

# Tool 1: Web search using Tavily
search_tool = TavilySearch(max_results=3)

# Tool 2: Calculator
@tool
def calculator(expression: str) -> str:
    """Evaluate a mathematical expression. Input should be a valid Python math expression like '2 + 2' or '15 * 4'."""
    try:
        result = eval(expression, {"__builtins__": {}}, {})
        return str(result)
    except Exception as e:
        return f"Error: {str(e)}"

# Tool 3: Word counter
@tool
def word_counter(text: str) -> str:
    """Count the number of words in a given text."""
    count = len(text.split())
    return f"The text contains {count} words."

# All tools available to the agent
tools = [search_tool, calculator, word_counter]