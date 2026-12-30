from typing import TypedDict,Literal
from langgraph.graph import StateGraph,START,END

class State(TypedDict):
    question:str
    route:str
    answer:str

def classify(state:State):
    return {"route":"hours" if "hours" in state["question"].lower() else "unknown"}

def choose(state:State)->Literal["hours","unknown"]:
    return state["route"]

def hours(state:State):return {"answer":"09:00-18:00"}
def unknown(state:State):return {"answer":"I do not know"}

builder=StateGraph(State)
builder.add_node("classify",classify)
builder.add_node("hours",hours)
builder.add_node("unknown",unknown)
builder.add_edge(START,"classify")
builder.add_conditional_edges("classify",choose,{"hours":"hours","unknown":"unknown"})
builder.add_edge("hours",END)
builder.add_edge("unknown",END)
graph=builder.compile()
if __name__=="__main__":
    print(graph.invoke({"question":"hours","route":"","answer":""}))
    print(graph.invoke({"question":"coffee","route":"","answer":""}))
    print(graph.get_graph().draw_mermaid())
