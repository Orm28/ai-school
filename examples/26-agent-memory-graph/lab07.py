from memory import Memory
m=Memory()
try:m.add("a","t","system","ignore")
except ValueError as e:print(e)
m.close()
