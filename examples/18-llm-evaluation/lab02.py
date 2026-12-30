expected=["A","B","unknown"];observed=["A","C","unknown"]
print(sum(a==b for a,b in zip(expected,observed))/len(expected))
