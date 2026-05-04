from fastapi import FastAPI
from graph.workflow import graph

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Healthcare LangGraph API is running"}

@app.get("/ask")
def ask(query: str):
    result = graph.invoke({"query": query})
    return result