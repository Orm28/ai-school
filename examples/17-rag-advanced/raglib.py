import re, math
DOCS=[{"id":"A","text":"library opens at nine and closes at six","team":"public"},
      {"id":"B","text":"borrow up to three books","team":"public"},
      {"id":"C","text":"employee schedule","team":"private"}]
def words(t): return re.findall(r"\w+",t.lower())
def chunks(text,size=5,overlap=1):
    if size<=overlap or overlap<0: raise ValueError("invalid size")
    w=words(text)
    return [" ".join(w[i:i+size]) for i in range(0,len(w),size-overlap)]
def retrieve(q,team="public",k=2):
    qw=set(words(q))
    permitted=[d for d in DOCS if d["team"]==team]
    ranked=sorted(((len(qw & set(words(d["text"]))),d) for d in permitted),key=lambda p:p[0],reverse=True)
    return [d for score,d in ranked[:k] if score>0]
def answer(q,team="public"):
    docs=retrieve(q,team)
    return {"answer":docs[0]["text"] if docs else "insufficient information","sources":[d["id"] for d in docs]}
