from fastapi import FastAPI
from pydantic import BaseModel, Field
import re

app = FastAPI()
DOCS = [
    {"id": "hours", "text": "הספרייה פתוחה בין 09:00 ל-18:00"},
    {"id": "borrow", "text": "אפשר לשאול עד שלושה ספרים"},
    {"id": "wifi", "text": "בספרייה יש Wi-Fi חינם"},
]

class Question(BaseModel):
    question: str = Field(min_length=2, max_length=500)

def words(text):
    return set(re.findall(r"\w+", text.lower()))

def retrieve(question):
    ranked = sorted(DOCS, key=lambda d: len(
        words(question) & words(d["text"])), reverse=True)
    return [d for d in ranked[:2]
            if words(question) & words(d["text"])]

@app.get("/")
def health():
    return {"status": "ok"}

@app.post("/ask")
def ask(body: Question):
    docs = retrieve(body.question)
    if not docs:
        return {"answer": "אין מספיק מידע", "sources": []}
    return {"answer": docs[0]["text"],
            "sources": [docs[0]["id"]]}
