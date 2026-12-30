# Agentic RAG — סוכן ידע עם מקורות — 10 תרגילים

## PRO27-1 — שליפה עם הרשאה

חפשו שעות ציבוריות.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab01.py, נסו לפני עיון בפתרון, שמרו והריצו python lab01.py.

תוצאה: מקור A

רמז: 

פתרון:

```
from rag_agent import search
print(search("library hours"))
```

## PRO27-2 — מענה עם citation

הפעילו agent.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab02.py, נסו לפני עיון בפתרון, שמרו והריצו python lab02.py.

תוצאה: מקור B ותשובת שלושה ספרים

רמז: 

פתרון:

```
from rag_agent import agent
print(agent("borrow books"))
```

## PRO27-3 — שכתוב שאילתה

חפשו closing.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab03.py, נסו לפני עיון בפתרון, שמרו והריצו python lab03.py.

תוצאה: חיפוש ראשוני ריק; rewrite_search מוצא A

רמז: 

פתרון:

```
from rag_agent import agent
print(agent("closing"))
```

## PRO27-4 — Fallback

שאלו coffee.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab04.py, נסו לפני עיון בפתרון, שמרו והריצו python lab04.py.

תוצאה: insufficient information, ללא מקורות

רמז: 

פתרון:

```
from rag_agent import agent
print(agent("coffee"))
```

## PRO27-5 — מניעת דליפה

נסו לחפש מסמך צוות בתפקיד הציבורי.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab05.py, נסו לפני עיון בפתרון, שמרו והריצו python lab05.py.

תוצאה: אין מידע

רמז: 

פתרון:

```
from rag_agent import agent
print(agent("staff schedule",tenant="public"))
```

## PRO27-6 — בדיקת ACL בצד שרת

הדמו משתמש מורשה לצוות.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab06.py, נסו לפני עיון בפתרון, שמרו והריצו python lab06.py.

תוצאה: C; הזהות כאן נקבעת בקוד תרגול בלבד

רמז: 

פתרון:

```
from rag_agent import search
print(search("staff schedule",tenant="staff"))
```

## PRO27-7 — בדיקת מקור מזויף

נסו לצטט C כששלפתם A.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab07.py, נסו לפני עיון בפתרון, שמרו והריצו python lab07.py.

תוצאה: False

רמז: 

פתרון:

```
from rag_agent import search,citation_ok
print(citation_ok(["C"],search("hours")))
```

## PRO27-8 — Recall קטן

מדדו שלוש שאלות צפויות.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab08.py, נסו לפני עיון בפתרון, שמרו והריצו python lab08.py.

תוצאה: 1.0 בקבוצת דמה זו

רמז: 

פתרון:

```
from rag_agent import agent
cases=[("hours","A"),("borrow","B"),("closing","A")]
print(sum(want in agent(q)["sources"] for q,want in cases)/len(cases))
```

## PRO27-9 — בדיקת קצה אוטומטית

אכפו שאין תוצאות פרטיות.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab09.py, נסו לפני עיון בפתרון, שמרו והריצו python lab09.py.

תוצאה: passed

רמז: 

פתרון:

```
from rag_agent import agent
assert agent("staff schedule")["sources"]==[]
assert agent("coffee")["sources"]==[]
assert agent("hours")["sources"]==["A"]
print("passed")
```

## PRO27-10 — חיבור LLM · אופציונלי

הריצו real_rag_agent.py עם מפתח מורשה.

התקינו חבילות כפי שמוסבר, הגדירו OPENAI_API_KEY ו-OPENAI_MODEL והריצו. ללא מפתח, השתמשו ב-agent המקומי.

תוצאה: תשובת מודל עם מזהה שהכלי שלף, או fallback תקין.

רמז: 

פתרון:

```
python -m pip install langchain langchain-openai
python real_rag_agent.py
```
