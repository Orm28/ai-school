allowed={"A","B"}
cited=["A","C"]
print(all(x in allowed for x in cited))
