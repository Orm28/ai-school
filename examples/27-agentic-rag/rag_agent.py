import re
DOCS=[
 {"id":"A","tenant":"public","text":"Library hours: 09:00 to 18:00."},
 {"id":"B","tenant":"public","text":"Borrow up to three books."},
 {"id":"C","tenant":"staff","text":"Staff schedule: internal only."}
]
def tokens(text):return set(re.findall(r"\w+",text.lower()))
def search(question,tenant="public",k=2):
    # Fixed tenant supplied by trusted application context, not the model.
    q=tokens(question)
    docs=[d for d in DOCS if d["tenant"]==tenant]
    hits=sorted(((len(q & tokens(d["text"])),d) for d in docs),key=lambda x:x[0],reverse=True)
    return [dict(d) for score,d in hits[:k] if score>0]
def rewrite(question):
    return question.lower().replace("closing","hours").replace("closes","hours")
def agent(question,tenant="public"):
    hits=search(question,tenant)
    steps=[{"action":"search","ids":[d["id"] for d in hits]}]
    if not hits:
        hits=search(rewrite(question),tenant)
        steps.append({"action":"rewrite_search","ids":[d["id"] for d in hits]})
    if not hits:return {"answer":"insufficient information","sources":[],"steps":steps}
    # Extractive mock answer: text copied from retrieved source, no model.
    return {"answer":hits[0]["text"],"sources":[hits[0]["id"]],"steps":steps}
def citation_ok(answer_ids,hits):
    return set(answer_ids)<= {d["id"] for d in hits}
