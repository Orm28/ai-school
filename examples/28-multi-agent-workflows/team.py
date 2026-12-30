from dataclasses import dataclass

FACTS={"hours":"09:00-18:00","books":"3 books"}
@dataclass
class Work:
    question:str
    source:str=""
    fact:str=""
    draft:str=""
    approved:bool=False

def researcher(work):
    key="hours" if "hours" in work.question.lower() else "books" if "books" in work.question.lower() else ""
    work.source=key
    work.fact=FACTS.get(key,"")
    return work
def writer(work):
    work.draft=work.fact if work.fact else "No information"
    return work
def reviewer(work):
    work.approved=bool(work.source and work.draft==FACTS.get(work.source))
    return work
def supervisor(question,max_rounds=2,writer_fn=writer):
    w=Work(question)
    for i in range(max_rounds):
        w=researcher(w)
        w=writer_fn(w)
        w=reviewer(w)
        if w.approved:
            return {"answer":w.draft,"source":w.source,"rounds":i+1}
        if not w.fact:break
    return {"answer":"insufficient verified information","source":None,"rounds":i+1 if max_rounds else 0}
