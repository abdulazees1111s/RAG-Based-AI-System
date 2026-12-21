from fastapi import FastAPI
from query import ask_question
from middleware import TimeMiddleware

app = FastAPI()
app.add_middleware(TimeMiddleware)

@app.get("/")
def home():
    return {"message": "RAG AI System Running"}

@app.get("/ask")
def ask(question: str):
    answer = ask_question(question)
    return {"answer": answer}

