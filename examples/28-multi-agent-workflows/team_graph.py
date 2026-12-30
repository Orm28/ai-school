from typing import TypedDict,Literal
from langgraph.graph import StateGraph,START,END
from team import Work,researcher,writer,reviewer
class S(TypedDict):
    question:str
    source:str
    fact:str
    draft:str
    approved:bool
def find(s:S):
    w=researcher(Work(s["question"]))
    return {"source":w.source,"fact":w.fact}
def draft(s:S):
    w=writer(Work(s["question"],s["source"],s["fact"]))
    return {"draft":w.draft}
def review(s:S):
    w=reviewer(Work(s["question"],s["source"],s["fact"],s["draft"]))
    return {"approved":w.approved}
def reject(s:S):return {"draft":"insufficient verified information","source":""}
def route(s:S)->Literal["ok","reject"]:
    return "ok" if s["approved"] else "reject"
g=StateGraph(S)
for name,fn in [("find",find),("draft",draft),("review",review),("reject",reject)]:g.add_node(name,fn)
g.add_edge(START,"find");g.add_edge("find","draft");g.add_edge("draft","review")
g.add_conditional_edges("review",route,{"ok":END,"reject":"reject"})
g.add_edge("reject",END)
app=g.compile()
print(app.invoke({"question":"hours","source":"","fact":"","draft":"","approved":False}))
