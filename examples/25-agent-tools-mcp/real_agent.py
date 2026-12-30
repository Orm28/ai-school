import os
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from tools_demo import lookup_book,hours

model=ChatOpenAI(model=os.environ["OPENAI_MODEL"],timeout=20,max_retries=1)
agent=create_agent(model=model,tools=[lookup_book,hours],
                   system_prompt="Use tools for factual answers. If unknown, say you do not know.")
result=agent.invoke({"messages":[{"role":"user","content":"How many Moon books are available?"}]},
                    config={"recursion_limit":8})
for message in result["messages"]:
    print(type(message).__name__,str(message.content)[:300])
