from math import sqrt
def cosine(a,b):
    if len(a)!=len(b): raise ValueError("dimension mismatch")
    dot=sum(x*y for x,y in zip(a,b))
    norm=sqrt(sum(x*x for x in a)*sum(y*y for y in b))
    return dot/norm if norm else 0.0
print(cosine([1,0],[1,0]))
print(cosine([1,0],[0,1]))
