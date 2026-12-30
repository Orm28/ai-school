import re
POLICIES={
 "hours":{"text":"הספרייה פתוחה בין 09:00 ל-18:00","terms":["שעות","פתוחה","פתוח","מתי","hours"]},
 "loans":{"text":"אפשר לשאול עד שלושה ספרים","terms":["השאלה","ספרים","לשאול","borrow","books"]},
 "wifi":{"text":"בספרייה יש Wi-Fi חינם","terms":["אינטרנט","wifi","wi-fi"]}
}
def policy_lookup(question:str):
    if not isinstance(question,str) or len(question)>500:return []
    q=question.lower()
    return [{"id":k,"text":v["text"]} for k,v in POLICIES.items() if any(t in q for t in v["terms"])]
def run(question:str):
    if not isinstance(question,str) or not 2<=len(question.strip())<=500:raise ValueError("Invalid question")
    if any(t in question.lower() for t in ["פתח פנייה","create ticket","draft ticket"]):
        return {"answer":"טיוטת פנייה לבדיקה אנושית בלבד. לא נשלחה פנייה.","sources":[],"trace":[{"step":"draft only","ok":True}],"mode":"mock","status":"needs_review"}
    hits=policy_lookup(question)
    if not hits:return {"answer":"אין מספיק מידע","sources":[],"trace":[{"step":"retrieve","ok":False}],"mode":"mock","status":"unknown"}
    return {"answer":hits[0]["text"],"sources":[hits[0]],"trace":[{"step":"route","ok":True},{"step":"retrieve","ok":True},{"step":"verify source","ok":True}],"mode":"mock","status":"done"}
