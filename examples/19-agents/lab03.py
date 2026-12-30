def valid(x):return isinstance(x,str) and 0<len(x)<=40
print(valid("moon"),valid(99))
