from memory import Memory
m=Memory();m.add("a","t","user","hello");m.clear("a","t");print(m.recent("a","t"));m.close()
