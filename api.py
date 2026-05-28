from fastapi import FastAPI
from pydantic import BaseModel

from src.agent import ResearchAgent

app = FastAPI(title="Agentic Research Assistant", version="1.0.0")


class AgentRequest(BaseModel):
    query: str


@app.get("/")
def home():
    return {"message": "Agentic Research Assistant is running. Go to /docs for API testing."}


@app.post("/run")
def run_agent(request: AgentRequest):
    agent = ResearchAgent()
    return agent.run(request.query)
