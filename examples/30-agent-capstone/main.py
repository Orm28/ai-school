from pathlib import Path
import os
from fastapi import FastAPI,HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel,Field
from core import run

app=FastAPI(title="AI School Agent Demo")
class Ask(BaseModel):
    question:str=Field(min_length=2,max_length=500)
@app.get("/")
def home():
    return FileResponse(Path(__file__).with_name("index.html"))
@app.get("/health")
def health():
    return {"ok":True,"mode":os.environ.get("AGENT_MODE","mock")}
@app.post("/api/ask")
def ask(body:Ask):
    if not body.question.strip():raise HTTPException(422,"Question is empty")
    try:
        if os.environ.get("AGENT_MODE","mock")=="real":
            from live import run_live
            return run_live(body.question)
        return run(body.question)
    except ValueError:raise HTTPException(422,"Invalid question")
    except Exception:raise HTTPException(503,"Agent currently unavailable")
