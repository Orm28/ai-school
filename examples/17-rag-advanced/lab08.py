from raglib import retrieve
expected={"A","B"}
hits={d["id"] for d in retrieve("library books")}
print(len(expected & hits)/len(expected))
