from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv
from app.tools import tools

load_dotenv()

# Initialize Groq LLM
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,
)

# System prompt
system_message = SystemMessage(content="""You are a helpful AI assistant with access to tools.
You can search the web, do calculations, and count words.
Always think step by step and use tools when needed.""")

# Create the agent using LangGraph
agent = create_react_agent(llm, tools)

def run_agent(user_input: str) -> str:
    """Run the agent with a user message and return the response."""
    messages = [system_message, HumanMessage(content=user_input)]
    result = agent.invoke({"messages": messages})
    return result["messages"][-1].content