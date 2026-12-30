import os, asyncio, secrets
from fastapi import FastAPI, HTTPException, Header
from pydantic import BaseModel, Field
app=FastAPI()
class Ask(BaseModel):
    question: str=Field(min_length=2,max_length=500)
class Answer(BaseModel):
    answer: str
@app.get("/health")
def health(): return {"ok":True}
@app.get("/ready")
def ready(): return {"ready":True}
@app.post("/ask",response_model=Answer)
async def ask(body:Ask, x_api_key:str|None=Header(default=None)):
    expected=os.environ.get("DEMO_API_KEY")
    if not expected or not x_api_key or not secrets.compare_digest(expected,x_api_key):
        raise HTTPException(401,"Unauthorized")
    await asyncio.sleep(.01)
    return {"answer":"Mock: "+body.question}
