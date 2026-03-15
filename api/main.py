
from fastapi import FastAPI
from pydantic import BaseModel
from modules.pipeline import rag_answer

app = FastAPI()

class Query(BaseModel):
    question: str

@app.post("/ask")
def ask(query: Query):
    return {"answer": rag_answer(query.question)}
