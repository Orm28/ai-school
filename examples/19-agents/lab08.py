from typing import TypedDict
from langgraph.graph import StateGraph, START, END
class State(TypedDict):
    question:str
    answer:str
def retrieve(state:State):
    return {"answer":"mock result for "+state["question"]}
g=StateGraph(State)
g.add_node("retrieve",retrieve)
g.add_edge(START,"retrieve")
g.add_edge("retrieve",END)
graph=g.compile()
print(graph.invoke({"question":"books","answer":""}))
