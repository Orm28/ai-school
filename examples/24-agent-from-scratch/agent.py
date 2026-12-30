from dataclasses import dataclass,field

@dataclass
class State:
    question:str
    observations:list=field(default_factory=list)
    status:str="running"

def stock(book:str)->str:
    return {"moon":"available","sun":"unavailable"}.get(book.lower(),"unknown")

def hours()->str:
    return "09:00-18:00"

def choose(state:State)->dict:
    # Deterministic mock planner; a real planner would use an LLM.
    if state.observations:
        return {"action":"finish","answer":state.observations[-1]["result"]}
    q=state.question.lower()
    if "moon" in q:return {"action":"tool","name":"stock","args":{"book":"moon"}}
    if "sun" in q:return {"action":"tool","name":"stock","args":{"book":"sun"}}
    if "hours" in q:return {"action":"tool","name":"hours","args":{}}
    return {"action":"finish","answer":"I do not have enough information"}

def execute(name,args):
    if name=="stock" and set(args)=={"book"} and isinstance(args["book"],str):
        return stock(args["book"])
    if name=="hours" and args=={}:return hours()
    return "blocked: invalid or unknown tool"

def run(question,max_steps=3,planner=choose):
    if not isinstance(question,str) or not 1<=len(question.strip())<=200:
        raise ValueError("question must contain 1-200 characters")
    state=State(question)
    for _ in range(max_steps):
        decision=planner(state)
        if decision.get("action")=="finish":
            state.status="done"
            return {"status":state.status,"answer":decision["answer"],"trace":state.observations}
        if decision.get("action")!="tool":
            return {"status":"blocked","answer":"Invalid decision","trace":state.observations}
        result=execute(decision.get("name",""),decision.get("args",{}))
        state.observations.append({"tool":decision.get("name"),"result":result})
    return {"status":"limit","answer":"Step limit reached","trace":state.observations}

if __name__=="__main__":
    print(run("Is Moon available?"))
