rankings=[["A","B","C"],["B","A","D"]]
scores={}
for ranking in rankings:
    for i,key in enumerate(ranking,1):scores[key]=scores.get(key,0)+1/(60+i)
print(sorted(scores,key=scores.get,reverse=True))
