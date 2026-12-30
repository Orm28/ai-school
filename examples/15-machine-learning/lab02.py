actual=[2,4,6]; pred=[3,4,4]
print(sum(abs(a-b) for a,b in zip(actual,pred))/len(actual))
