from memory import Memory
m=Memory()
for i in range(4):m.add("a","t","user",str(i))
print(m.recent("a","t",2));m.close()
