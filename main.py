
from fastapi import FastAPI
from agents.workflow import run_workflow

app = FastAPI()

@app.get("/")
def home():
    return {"message": "CodeFlow AI Agent Running"}

@app.post("/analyze")
def analyze(repo_url: str):
    result = run_workflow(repo_url)
    return result
