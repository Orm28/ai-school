from dataclasses import dataclass
import time,json,uuid
@dataclass
class Budget:
    remaining:int=3
    def take(self):
        if self.remaining<=0:return False
        self.remaining-=1
        return True

def tool_call(name,args,identity="public"):
    # In production identity is taken from validated auth, never supplied by an LLM.
    if name!="read_hours" or args!={}:return {"ok":False,"error":"denied"}
    if identity!="public":return {"ok":False,"error":"unauthorized"}
    return {"ok":True,"data":"09:00-18:00"}

def safe_run(proposals,budget=3):
    b=Budget(budget)
    trace=[]
    for name,args in proposals:
        if not b.take():return {"status":"limit","trace":trace}
        r=tool_call(name,args)
        trace.append({"tool":name,"ok":r["ok"]})
        if not r["ok"]:return {"status":"blocked","trace":trace}
    return {"status":"done","trace":trace}

def log_event(status,steps):
    return json.dumps({"request_id":str(uuid.uuid4()),"status":status,"steps":steps})
