from fastapi import FastAPI, HTTPException, Header
from pydantic import BaseModel,Field
import os,secrets
app=FastAPI()
seen=set()
class Event(BaseModel):
    event_id:str=Field(min_length=1,max_length=80)
    question:str=Field(min_length=2,max_length=500)
@app.post("/webhook")
def webhook(body:Event,x_demo_token:str|None=Header(default=None)):
    token=os.environ.get("WEBHOOK_DEMO_TOKEN")
    if not token or not x_demo_token or not secrets.compare_digest(token,x_demo_token):
        raise HTTPException(401,"Unauthorized")
    if body.event_id in seen: return {"status":"duplicate"}
    seen.add(body.event_id)
    return {"status":"accepted","answer":"mock: "+body.question}
