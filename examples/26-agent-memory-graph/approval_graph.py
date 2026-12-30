from typing import TypedDict
from langgraph.graph import StateGraph,START,END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt,Command

class State(TypedDict):
    draft:str
    result:str

def approve(state:State):
    approved=interrupt({"message":"Approve simulated draft?", "draft":state["draft"]})
    return {"result":"approved (simulation only)" if approved is True else "rejected"}

b=StateGraph(State)
b.add_node("approve",approve)
b.add_edge(START,"approve")
b.add_edge("approve",END)
g=b.compile(checkpointer=InMemorySaver())
config={"configurable":{"thread_id":"demo-1"}}
print(g.invoke({"draft":"Request extension for book loan","result":""},config))
decision=input("Approve simulated draft? yes/no: ").strip().lower()=="yes"
print(g.invoke(Command(resume=decision),config))
