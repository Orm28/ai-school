from agent import run
def stuck(state):return {"action":"tool","name":"hours","args":{}}
print(run("hours",max_steps=2,planner=stuck))
