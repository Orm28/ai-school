# AI-assisted Coding, Vibe Coding ו-Python UI — 10 תרגילים

## PRO20-1 — Acceptance criteria

כתבו דרישות למסך ספרייה.

ב-exercises-he.md רשמו קלט, פלט, טעינה, שגיאה ונגישות.

תוצאה: 5 דרישות שאפשר לבדוק.

רמז: 

פתרון:

```
Input label; ask button; loading; answer + sources; accessible error
```

## PRO20-2 — AI-assisted coding

בקשו פונקציה קטנה מכלי AI לבחירתכם.

בלי לשלוח מידע פרטי: בקשו פונקציה normalize עם 3 בדיקות.

תוצאה: קוד קצר, הסבר ובדיקות.

רמז: 

פתרון:

```
Write normalize(s: str) -> str. Trim and lower-case. Include three unit tests. No external packages.
```

## PRO20-3 — Review

בדקו שינוי מוצע.

פתחו git diff. חפשו שינוי לא קשור, שימוש בסודות וקלט לא מאומת.

תוצאה: מאשרים רק שינוי נדרש.

רמז: 

פתרון:

```
git diff
# inspect tests, security and scope
```

## PRO20-4 — Debug בעזרת AI

הסבירו SyntaxError מבלי להעלות סודות.

הדביקו רק הודעת שגיאה וקוד מזערי מורשה. בקשו סיבה ותיקון.

תוצאה: תיקון שנבדק בהרצה.

רמז: 

פתרון:

```
Explain the error. Suggest the smallest change. Add a regression test.
```

## PRO20-5 — Refactoring

בקשו חלוקה לפונקציות ללא שינוי התנהגות.

הריצו בדיקות לפני ואחרי. בצעו commit נפרד.

תוצאה: כל הבדיקות ממשיכות לעבור.

רמז: 

פתרון:

```
Refactor without changing output. Keep tests green.
```

## PRO20-6 — Lovable · אופציונלי

צרו אבטיפוס של ספרייה.

ב-Lovable צרו פרויקט חדש, הזינו פרומפט, בדקו preview, השתמשו באפשרות GitHub אם מורשית.

תוצאה: מסך נגיש עם טופס, loading, error ו-sources.

רמז: 

פתרון:

```
Build an original RTL library Q&A screen. Use mock data. No external accounts or API keys.
```

## PRO20-7 — Base44 · אופציונלי

צרו אפליקציה עם נתוני דמה.

ב-Base44 התחילו אפליקציה חדשה, עברו על preview, הגדרות גישה וייצוא/סנכרון לפי התוכנית.

תוצאה: אב טיפוס עם נתוני דמה בלבד.

רמז: 

פתרון:

```
Create an original Hebrew library dashboard. Use dummy data, read-only access, and an accessible search.
```

## PRO20-8 — Streamlit hello

הריצו ממשק פשוט.

python -m pip install streamlit; שמרו hello_streamlit.py והריצו python -m streamlit run hello_streamlit.py.

תוצאה: כותרת וכפתור.

רמז: 

פתרון:

```
import streamlit as st
st.title("Hello AI")
if st.button("Hello"): st.write("Hi!")
```

## PRO20-9 — Streamlit + REST

חברו לשרת.

הפעילו main.py בטרמינל ראשון ו-streamlit_app.py בשני. שאלו כמה ספרים אפשר לשאול.

תוצאה: תשובה מהשרת ומקור.

רמז: 

פתרון:

```
python -m uvicorn main:app --reload
python -m streamlit run streamlit_app.py
```

## PRO20-10 — H2O Wave · אופציונלי

הציגו כרטיס Python בדפדפן.

התקינו h2o-wave והפעילו wave run wave_app.

תוצאה: כרטיס AI School ב-/course.

רמז: 

פתרון:

```
wave run wave_app
```
