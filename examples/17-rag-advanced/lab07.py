from raglib import DOCS,words
q=set(words("borrow books"))
print(sorted(DOCS[:2],key=lambda d:len(q & set(words(d["text"]))),reverse=True)[0]["id"])
