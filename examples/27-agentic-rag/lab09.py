from rag_agent import agent
assert agent("staff schedule")["sources"]==[]
assert agent("coffee")["sources"]==[]
assert agent("hours")["sources"]==["A"]
print("passed")
