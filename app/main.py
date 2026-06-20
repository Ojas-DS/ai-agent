from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.agent import run_agent
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(
    title="AI Agent API",
    description="Autonomous AI agent powered by LangGraph + Groq",
    version="1.0.0"
)

class QueryRequest(BaseModel):
    question: str

class QueryResponse(BaseModel):
    question: str
    answer: str

@app.get("/")
def root():
    return {"status": "AI Agent is running!"}

@app.post("/ask", response_model=QueryResponse)
async def ask_agent(request: QueryRequest):
    try:
        answer = run_agent(request.question)
        return QueryResponse(question=request.question, answer=answer)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
def health_check():
    return {"status": "healthy"}