# FastAPI מתקדם, API contracts ו-Microservices — 10 תרגילים

## PRO13-1 — Health

בדקו liveness.

הריצו main.py לפי ההוראות ופתחו /health.

תוצאה: 200 ו-ok true.

רמז: 

פתרון:

```
GET /health
{"ok":true}
```

## PRO13-2 — Readiness

בדקו /ready.

פתחו /ready בדפדפן.

תוצאה: ready true (מדומה).

רמז: 

פתרון:

```
GET /ready
{"ready":true}
```

## PRO13-3 — OpenAPI

פתחו תיעוד בשתי צורות.

פתחו /docs ו-/redoc.

תוצאה: אותם endpoints בשני ממשקים.

רמז: 

פתרון:

```
/docs
/redoc
/openapi.json
```

## PRO13-4 — שדה נדרש

שלחו שאלה קצרה מדי.

ב-/docs POST /ask עם question="a".

תוצאה: 422 (הגוף לא תואם סכמה).

רמז: 

פתרון:

```
{"question":"a"}
```

## PRO13-5 — אימות

שלחו בקשה ללא מפתח.

ב-/docs הזינו question="hello" ואל תמלאו x-api-key.

תוצאה: 401.

רמז: 

פתרון:

```
POST /ask
{"question":"hello"}
```

## PRO13-6 — קריאה מאומתת

שלחו question="hello" עם המפתח המקומי.

הגדירו DEMO_API_KEY כ-local-demo, הפעילו שרת ואז שלחו x-api-key: local-demo ב-Swagger.

תוצאה: 200 ו-Mock: hello.

רמז: 

פתרון:

```
x-api-key: local-demo
{"question":"hello"}
```

## PRO13-7 — Pydantic

בדקו מודל עם טיפוס תקין ושגוי.

פתחו את הטרמינל בתיקיית הפרק. התקינו pydantic דרך חבילות FastAPI. פתחו את lab07.py, נסו לפני עיון בפתרון, שמרו והריצו python lab07.py.

תוצאה: אובייקט ואז invalid

רמז: 

פתרון:

```
from pydantic import BaseModel, Field, ValidationError
class Ask(BaseModel): question: str=Field(min_length=2)
print(Ask(question="AI").model_dump())
try: Ask(question="")
except ValidationError: print("invalid")
```

## PRO13-8 — בדיקת API

הפעילו TestClient מבלי להריץ שרת.

פתחו את הטרמינל בתיקיית הפרק. התקינו fastapi[standard] httpx. פתחו את lab08.py, נסו לפני עיון בפתרון, שמרו והריצו python lab08.py.

תוצאה: 3 checks passed

רמז: 

פתרון:

```
import os
os.environ["DEMO_API_KEY"]="local-demo"
from fastapi.testclient import TestClient
from main import app
c=TestClient(app)
assert c.get("/health").json()["ok"]
assert c.post("/ask",json={"question":"hello"}).status_code==401
assert c.post("/ask",json={"question":"hello"},headers={"x-api-key":"local-demo"}).status_code==200
print("3 checks passed")
```

## PRO13-9 — Microservice contract

תכננו שירות חיפוש ושירות יצירה.

רשמו ממשקים וקודי שגיאה.

תוצאה: חיפוש מחזיר sources והיוצר לא חייב לדעת את DB.

רמז: 

פתרון:

```
POST /retrieve → {"sources":[]}
POST /answer → {"answer":"..."}
Timeout → 504/appropriate error
```

## PRO13-10 — Authorization

משתמש A לא רשאי לקרוא מסמך B.

תארו איפה אוכפים הרשאות.

תוצאה: השרת בודק זהות והרשאות לפני retrieval, לא בפרומפט.

רמז: 

פתרון:

```
Verified identity → ACL filter → retrieve → generate
```
