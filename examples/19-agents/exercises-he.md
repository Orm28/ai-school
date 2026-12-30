# AI Agents, LangGraph, CrewAI, AutoGen ו-Tool Calling — 10 תרגילים

## PRO19-1 — כלי קריאה

קראו מלאי מקומי.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab01.py, נסו לפני עיון בפתרון, שמרו והריצו python lab01.py.

תוצאה: available

רמז: 

פתרון:

```
from agents_demo import stock
print(stock("moon"))
```

## PRO19-2 — Allowlist

אסרו כלי שלא הוגדר.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab02.py, נסו לפני עיון בפתרון, שמרו והריצו python lab02.py.

תוצאה: blocked

רמז: 

פתרון:

```
from agents_demo import stock
tools={"stock":stock}
name="delete_all"
print("blocked" if name not in tools else tools[name]("moon"))
```

## PRO19-3 — Tool arguments

בדקו סוג פרמטר.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab03.py, נסו לפני עיון בפתרון, שמרו והריצו python lab03.py.

תוצאה: True False

רמז: 

פתרון:

```
def valid(x):return isinstance(x,str) and 0<len(x)<=40
print(valid("moon"),valid(99))
```

## PRO19-4 — State

הפעילו loop מוגבל.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab04.py, נסו לפני עיון בפתרון, שמרו והריצו python lab04.py.

תוצאה: תשובה available ומצב צעדים

רמז: 

פתרון:

```
from agents_demo import run_mock
print(run_mock("check book"))
```

## PRO19-5 — Bounded loop

עצרו אחרי 3 צעדים.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab05.py, נסו לפני עיון בפתרון, שמרו והריצו python lab05.py.

תוצאה: 3 צעדים ואז stopped

רמז: 

פתרון:

```
for i in range(3):
    print("step",i+1)
else: print("stopped")
```

## PRO19-6 — אישור אדם

חסמו פעולה משנה מצב ללא אישור.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab06.py, נסו לפני עיון בפתרון, שמרו והריצו python lab06.py.

תוצאה: needs approval

רמז: 

פתרון:

```
def execute(approved):
    return "would execute demo operation" if approved else "needs approval"
print(execute(False))
```

## PRO19-7 — Multi-agent מדומה

חברו כותב ובודק מקומי.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab07.py, נסו לפני עיון בפתרון, שמרו והריצו python lab07.py.

תוצאה: pass

רמז: 

פתרון:

```
def writer():return "Closes at 18:00"
def reviewer(text):return "pass" if "18:00" in text else "review"
print(reviewer(writer()))
```

## PRO19-8 — LangGraph בפועל

בנו graph עם צומת מקומי.

פתחו את הטרמינל בתיקיית הפרק. python -m pip install langgraph פתחו את lab08.py, נסו לפני עיון בפתרון, שמרו והריצו python lab08.py.

תוצאה: mock result for books

רמז: 

פתרון:

```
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

```

## PRO19-9 — CrewAI · API אופציונלי

הריצו שני תפקידים עם משימות מוגבלות.

פתחו את הטרמינל בתיקיית הפרק. בסביבה נפרדת python -m pip install crewai והגדירו OPENAI_API_KEY ו-OPENAI_MODEL. פתחו את lab09.py, נסו לפני עיון בפתרון, שמרו והריצו python lab09.py.

תוצאה: סיכום ובדיקת מקור; הפלט משתנה

רמז: 

פתרון:

```
import os
from crewai import Agent, Task, Crew, Process
model="openai/"+os.environ["OPENAI_MODEL"]
researcher=Agent(role="Librarian",goal="Summarize provided public library policy",backstory="A careful librarian",llm=model,allow_delegation=False)
reviewer=Agent(role="Reviewer",goal="Check summary against given policy",backstory="Checks claims",llm=model,allow_delegation=False)
t1=Task(description="Summarize only this fact: library closes at 18:00.",expected_output="One sentence",agent=researcher)
t2=Task(description="Verify that the summary says 18:00 or flag unsupported claims.",expected_output="A short verification",agent=reviewer,context=[t1])
print(Crew(agents=[researcher,reviewer],tasks=[t1,t2],process=Process.sequential).kickoff())

```

## PRO19-10 — AutoGen · API אופציונלי

הריצו שיחה של שני סוכנים עם 2 תורות לכל היותר.

פתחו את הטרמינל בתיקיית הפרק. בסביבה נפרדת python -m pip install autogen-agentchat "autogen-ext[openai]" והגדירו משתני סביבה. פתחו את lab10.py, נסו לפני עיון בפתרון, שמרו והריצו python lab10.py.

תוצאה: הודעות writer/reviewer; הפלט משתנה

רמז: 

פתרון:

```
import asyncio,os
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_ext.models.openai import OpenAIChatCompletionClient
async def main():
    client=OpenAIChatCompletionClient(model=os.environ["OPENAI_MODEL"])
    try:
        a=AssistantAgent("writer",client,system_message="Summarize only library closes at 18:00.")
        b=AssistantAgent("reviewer",client,system_message="Check the provided factual summary.")
        group=RoundRobinGroupChat([a,b],max_turns=2)
        print(await group.run(task="Library closes at 18:00. Summarize and check."))
    finally:
        await client.close()
asyncio.run(main())

```
