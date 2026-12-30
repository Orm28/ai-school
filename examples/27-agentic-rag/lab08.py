from rag_agent import agent
cases=[("hours","A"),("borrow","B"),("closing","A")]
print(sum(want in agent(q)["sources"] for q,want in cases)/len(cases))
