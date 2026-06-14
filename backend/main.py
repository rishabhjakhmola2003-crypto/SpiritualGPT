from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from search_gita import search_gita


app = FastAPI(title="PrabhupadaGPT API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174",
        "http://localhost:5175",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:5174",
        "http://127.0.0.1:5175",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class Question(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "message": "Hare Krishna. PrabhupadaGPT API is running.",
    }


@app.post("/ask")
def ask(data: Question):
    question = data.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty.",
        )

    try:
        results = search_gita(question)
    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail="Could not search Bhagavad Gita right now.",
        ) from exc

    return {
        "question": question,
        "results": results
    }