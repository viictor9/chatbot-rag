from fastapi import FastAPI
from pydantic import BaseModel
from rag_pipeline import generate_answer

app = FastAPI()

class Query(BaseModel):
    question: str


@app.post("/chat")
def chat(query: Query):

    answer, sources = generate_answer(query.question)

    return {
        "question": query.question,
        "answer": answer,
        "sources": sources
    }