from agent import State,choose
s=State("moon")
print(choose(s))
s.observations.append({"result":"available"})
print(choose(s))
