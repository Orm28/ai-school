# Webhooks, Make, n8n ואוטומציה — 10 תרגילים

## PRO21-1 — Trigger vs action

זהו מה מפעיל תהליך.

כתבו דוגמה למילוי טופס ולשליחת הודעה.

תוצאה: טופס → אירוע, הודעה → פעולה.

רמז: 

פתרון:

```
Trigger: form submitted
Action: create response
```

## PRO21-2 — Polling מול Webhook

בחרו מתי להשתמש בכל סוג.

השוו בדיקה כל דקה מול HTTP POST בעת שינוי.

תוצאה: Webhook אירוע; Polling בדיקה יזומה.

רמז: 

פתרון:

```
Polling = periodic request; Webhook = push event
```

## PRO21-3 — JSON payload

תכננו אירוע דמה.

כתבו קובץ JSON עם id ושאלה.

תוצאה: מזהה אירוע וקלט.

רמז: 

פתרון:

```
{"event_id":"e1","question":"hours"}
```

## PRO21-4 — POST Webhook

שלחו דרך Swagger.

הפעילו main.py ופתחו /docs, POST /webhook עם x-demo-token.

תוצאה: accepted ומענה mock.

רמז: 

פתרון:

```
x-demo-token: local-demo
{"event_id":"e1","question":"hours"}
```

## PRO21-5 — Idempotency

שלחו e1 שוב.

אותו שרת ואותו token.

תוצאה: duplicate.

רמז: 

פתרון:

```
{"event_id":"e1","question":"hours"}
```

## PRO21-6 — אימות

שלחו token שגוי.

ב-Swagger הכניסו wrong.

תוצאה: 401.

רמז: 

פתרון:

```
x-demo-token: wrong
```

## PRO21-7 — בדיקת webhook

שלחו פעמיים עם TestClient.

פתחו את הטרמינל בתיקיית הפרק. התקינו fastapi[standard] httpx. פתחו את lab07.py, נסו לפני עיון בפתרון, שמרו והריצו python lab07.py.

תוצאה: pass

רמז: 

פתרון:

```
import os
os.environ["WEBHOOK_DEMO_TOKEN"]="local-demo"
from fastapi.testclient import TestClient
from main import app
c=TestClient(app);h={"x-demo-token":"local-demo"};data={"event_id":"test","question":"hours"}
assert c.post("/webhook",headers=h,json=data).json()["status"]=="accepted"
assert c.post("/webhook",headers=h,json=data).json()["status"]=="duplicate"
print("pass")
```

## PRO21-8 — n8n · אופציונלי

צרו workflow test עם webhook ותגובה.

הפעילו Docker לפי השיעור, צרו Webhook POST + Respond to Webhook, שלחו test JSON.

תוצאה: תגובה קבועה ב-test בלבד.

רמז: 

פתרון:

```
Webhook → Respond to Webhook
{"status":"ok"}
```

## PRO21-9 — Make · אופציונלי

צרו Scenario עם Custom webhook.

בחשבון מורשה, Run once, שלחו נתוני דמה והוסיפו Webhook response.

תוצאה: רואים את האירוע והתגובה.

רמז: 

פתרון:

```
Webhooks / Custom webhook → Webhook response
{"status":"ok"}
```

## PRO21-10 — תכנון אוטומציה בטוח

צרו תהליך ממסמך חדש לעדכון אינדקס.

ציינו תור, אימות, מניעת כפילות, אישור אנושי במקרה שגיאה.

תוצאה: אין גישה לנתונים ללא הרשאה.

רמז: 

פתרון:

```
Authenticated event → dedup → queue → validate file → ingest → log status
```
