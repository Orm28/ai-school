# סוכן AI ראשון — מאפס, בלי ספריות — 10 תרגילים

## PRO24-1 — קריאה לכלי

בדקו מלאי ספר ידוע ומספר שאינו מוכר.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab01.py, נסו לפני עיון בפתרון, שמרו והריצו python lab01.py.

תוצאה: available unknown

רמז: 

פתרון:

```
from agent import stock
print(stock("moon"),stock("other"))
```

## PRO24-2 — סוכן ראשון

הפעילו את run על שאלה על Moon.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab02.py, נסו לפני עיון בפתרון, שמרו והריצו python lab02.py.

תוצאה: done, available, trace אחד

רמז: 

פתרון:

```
from agent import run
print(run("Is Moon available?"))
```

## PRO24-3 — בחירה בין כלים

שלחו שאלה על שעות.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab03.py, נסו לפני עיון בפתרון, שמרו והריצו python lab03.py.

תוצאה: 09:00-18:00

רמז: 

פתרון:

```
from agent import run
print(run("What are the hours?"))
```

## PRO24-4 — תשובה במקרה לא מוכר

שאלו על קפה.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab04.py, נסו לפני עיון בפתרון, שמרו והריצו python lab04.py.

תוצאה: I do not have enough information, trace ריק

רמז: 

פתרון:

```
from agent import run
print(run("coffee?"))
```

## PRO24-5 — תצפיות ומצב

בדקו כיצד state משתנה.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab05.py, נסו לפני עיון בפתרון, שמרו והריצו python lab05.py.

תוצאה: tool ואז finish

רמז: 

פתרון:

```
from agent import State,choose
s=State("moon")
print(choose(s))
s.observations.append({"result":"available"})
print(choose(s))
```

## PRO24-6 — כלי לא מורשה

נסו לקרוא לכלי שאינו קיים.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab06.py, נסו לפני עיון בפתרון, שמרו והריצו python lab06.py.

תוצאה: blocked

רמז: 

פתרון:

```
from agent import execute
print(execute("delete_all",{}))
```

## PRO24-7 — וולידציה

בדקו קלט ריק.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab07.py, נסו לפני עיון בפתרון, שמרו והריצו python lab07.py.

תוצאה: הודעת שגיאה ברורה

רמז: 

פתרון:

```
from agent import run
try: run(" ")
except ValueError as e: print(e)
```

## PRO24-8 — מגבלת צעדים

הדמו מתכנן שחוזר על כלי ללא עצירה.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab08.py, נסו לפני עיון בפתרון, שמרו והריצו python lab08.py.

תוצאה: limit ו-2 תצפיות

רמז: 

פתרון:

```
from agent import run
def stuck(state):return {"action":"tool","name":"hours","args":{}}
print(run("hours",max_steps=2,planner=stuck))
```

## PRO24-9 — בדיקת רגרסיה

כתבו assert על סיום ועל חסר מקור.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab09.py, נסו לפני עיון בפתרון, שמרו והריצו python lab09.py.

תוצאה: 3 checks passed

רמז: 

פתרון:

```
from agent import run
assert run("moon")["answer"]=="available"
assert run("coffee")["trace"]==[]
assert run("hours",0)["status"]=="limit"
print("3 checks passed")
```

## PRO24-10 — תכננו סוכן שלכם

בחרו מטרה מציאותית, כלים מותרים ודרך סיום.

כתבו תכנון קצר ב-exercises-he.md. אין לחבר חשבון אמיתי עדיין.

תוצאה: תרשים פעולה עם fallback ומגבלה.

רמז: 

פתרון:

```
Goal: answer library questions
Allowed tools: stock, hours
Stop: answer found or max_steps=3
Unknown: abstain
```
