import os
from crewai import Agent, Task, Crew, Process
model="openai/"+os.environ["OPENAI_MODEL"]
researcher=Agent(role="Librarian",goal="Summarize provided public library policy",backstory="A careful librarian",llm=model,allow_delegation=False)
reviewer=Agent(role="Reviewer",goal="Check summary against given policy",backstory="Checks claims",llm=model,allow_delegation=False)
t1=Task(description="Summarize only this fact: library closes at 18:00.",expected_output="One sentence",agent=researcher)
t2=Task(description="Verify that the summary says 18:00 or flag unsupported claims.",expected_output="A short verification",agent=reviewer,context=[t1])
print(Crew(agents=[researcher,reviewer],tasks=[t1,t2],process=Process.sequential).kickoff())
