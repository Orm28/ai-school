# Multi-Agent: צוות, Supervisor, CrewAI ו-AutoGen — 10 תרגילים

## PRO28-1 — צוות ראשון

הפעילו supervisor על hours.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab01.py, נסו לפני עיון בפתרון, שמרו והריצו python lab01.py.

תוצאה: 09:00-18:00, source hours

רמז: 

פתרון:

```
from team import supervisor
print(supervisor("hours"))
```

## PRO28-2 — העברת משימה

בדקו את state אחרי researcher.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab02.py, נסו לפני עיון בפתרון, שמרו והריצו python lab02.py.

תוצאה: books 3 books

רמז: 

פתרון:

```
from team import Work,researcher
w=researcher(Work("books"));print(w.source,w.fact)
```

## PRO28-3 — כתב

נסחו מתוך fact בלבד.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab03.py, נסו לפני עיון בפתרון, שמרו והריצו python lab03.py.

תוצאה: 09:00-18:00

רמז: 

פתרון:

```
from team import Work,researcher,writer
w=writer(researcher(Work("hours")));print(w.draft)
```

## PRO28-4 — בודק

הכניסו טענה שגויה.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab04.py, נסו לפני עיון בפתרון, שמרו והריצו python lab04.py.

תוצאה: False

רמז: 

פתרון:

```
from team import Work,reviewer
w=Work("hours","hours","09:00-18:00","24 hours");print(reviewer(w).approved)
```

## PRO28-5 — סבבי תיקון מוגבלים

הדמו writer שגוי.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab05.py, נסו לפני עיון בפתרון, שמרו והריצו python lab05.py.

תוצאה: fallback לאחר 2 סבבים

רמז: 

פתרון:

```
from team import supervisor
def bad(w):w.draft="wrong";return w
print(supervisor("hours",max_rounds=2,writer_fn=bad))
```

## PRO28-6 — אין עובדה

שאלו על קפה.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab06.py, נסו לפני עיון בפתרון, שמרו והריצו python lab06.py.

תוצאה: אין מידע מאומת

רמז: 

פתרון:

```
from team import supervisor
print(supervisor("coffee"))
```

## PRO28-7 — בדיקת צוות

וודאו שתי תשובות ומקרה חסר.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab07.py, נסו לפני עיון בפתרון, שמרו והריצו python lab07.py.

תוצאה: passed

רמז: 

פתרון:

```
from team import supervisor
assert supervisor("hours")["source"]=="hours"
assert supervisor("books")["source"]=="books"
assert supervisor("coffee")["source"] is None
print("passed")
```

## PRO28-8 — LangGraph צוות · אופציונלי

הריצו team_graph.py.

התקינו langgraph והריצו את הקובץ; שנו question ל-coffee.

תוצאה: approved לשאלה נתמכת; fallback לשאלה חסרה.

רמז: 

פתרון:

```
python -m pip install langgraph
python team_graph.py
```

## PRO28-9 — CrewAI · אופציונלי

הריצו שני בעלי תפקידים.

בסביבה נפרדת הגדירו מפתח ומודל; התקינו crewai והריצו crew_team.py.

תוצאה: סיכום ובדיקה; אין הבטחת תוכן זהה.

רמז: 

פתרון:

```
python -m pip install crewai
python crew_team.py
```

## PRO28-10 — AutoGen · אופציונלי

הריצו שיחה עם שני סוכנים.

בסביבה נפרדת הגדירו מפתח ומודל; התקינו החבילות והריצו autogen_team.py.

תוצאה: תהליך שיחה מוגבל; ודאו עובדות.

רמז: 

פתרון:

```
python -m pip install autogen-agentchat "autogen-ext[openai]"
python autogen_team.py
```
