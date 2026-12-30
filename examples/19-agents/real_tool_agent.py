import os
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from agents_demo import stock

def lookup_stock(book: str) -> str:
    """Read demo stock for Moon or Sun. No writes."""
    if not isinstance(book,str) or len(book)>40:
        return "invalid book"
    return stock(book)

model=ChatOpenAI(model=os.environ["OPENAI_MODEL"],timeout=20,max_retries=1)
agent=create_agent(model=model,tools=[lookup_stock],system_prompt="Use the read-only tool to answer the stock question. Never invent availability.")
result=agent.invoke({"messages":[{"role":"user","content":"Is Moon available?"}]},config={"recursion_limit":8})
print(result["messages"][-1].content)
