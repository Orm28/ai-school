from agent import run
assert run("moon")["answer"]=="available"
assert run("coffee")["trace"]==[]
assert run("hours",0)["status"]=="limit"
print("3 checks passed")
