# פרויקט גמר — סוכן AI עם API וממשק — 10 תרגילים

## PRO30-1 — הפעלה ראשונה

הפעילו API ובדקו דף בית.

התקינו dependencies מ-requirements.txt והפעילו uvicorn.

תוצאה: מסך סוכן הספרייה בדפדפן.

רמז: 

פתרון:

```
python -m pip install -r requirements.txt
python -m uvicorn main:app --host 127.0.0.1 --port 8000 --reload
```

## PRO30-2 — שאלה על שעות

הפעילו את הסוכן מה-UI.

הקלידו מתי הספרייה פתוחה? ולחצו הפעל סוכן.

תוצאה: 09:00–18:00, source hours.

רמז: 

פתרון:

```
מתי הספרייה פתוחה?
```

## PRO30-3 — אין מקור

שאלו על מחיר קפה.

בדקו answer, sources ו-trace.

תוצאה: אין מספיק מידע, ללא מקורות.

רמז: 

פתרון:

```
מה מחיר הקפה?
```

## PRO30-4 — טיוטה לאישור

בקשו פנייה.

הקלידו פתח פנייה. בדקו שאין שינוי חיצוני.

תוצאה: needs_review וטקסט טיוטה בלבד.

רמז: 

פתרון:

```
פתח פנייה
```

## PRO30-5 — Swagger

שלחו POST /api/ask.

פתחו /docs, בחרו POST ואז Try it out ו-Execute.

תוצאה: JSON עם status, trace ומקורות.

רמז: 

פתרון:

```
{"question":"כמה ספרים?"}
```

## PRO30-6 — כלי עצמאי

בדקו חיפוש מדיניות.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab06.py, נסו לפני עיון בפתרון, שמרו והריצו python lab06.py.

תוצאה: hours

רמז: 

פתרון:

```
from core import policy_lookup
print(policy_lookup("מתי הספרייה פתוחה?"))
```

## PRO30-7 — תשובת fallback

בדקו שאין מקור כשהשאלה חסרה.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab07.py, נסו לפני עיון בפתרון, שמרו והריצו python lab07.py.

תוצאה: pass

רמז: 

פתרון:

```
from core import run
assert run("מה מחיר הקפה?")["sources"]==[]
print("pass")
```

## PRO30-8 — בדיקות אוטומטיות

הריצו את suite.

התקינו חבילות, הריצו unittest discover.

תוצאה: 6 בדיקות עוברות במצב mock.

רמז: 

פתרון:

```
python -m unittest discover -v
```

## PRO30-9 — מצב אמיתי · אופציונלי

הפעילו live.py דרך API.

הגדירו AGENT_MODE=real ומפתח ומודל מורשים; שאלו על שעות. החזירו AGENT_MODE=mock לאחר הבדיקה.

תוצאה: תשובה עם מקור או fallback, לא הבטחת טקסט זהה.

רמז: 

פתרון:

```
python -m pip install langchain langchain-openai
# set environment variables
python -m uvicorn main:app --host 127.0.0.1 --port 8000 --reload
```

## PRO30-10 — מוצר עצמאי לתיק עבודות

בנו סוכן ידע משלכם.

החליפו את עובדות POLICIES בנתונים מקוריים לא רגישים. הוסיפו מקור, 3 בדיקות, מדד זמן ותיעוד.

תוצאה: הדמו רץ מקומית, בדיקות וחוזה API מתועדים.

רמז: 

פתרון:

```
Goal: public FAQ agent
Tools: read-only lookup
Tests: known / missing / invalid
Limits: max input, max steps, no writes
```
