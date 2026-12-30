# בדיקות, אבטחה והפעלת סוכנים ב-Production — 10 תרגילים

## PRO29-1 — תרחיש תקין

אפשרו כלי read_hours.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab01.py, נסו לפני עיון בפתרון, שמרו והריצו python lab01.py.

תוצאה: done

רמז: 

פתרון:

```
from guard import safe_run
print(safe_run([("read_hours",{})]))
```

## PRO29-2 — כלי לא מורשה

נסו delete_all.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab02.py, נסו לפני עיון בפתרון, שמרו והריצו python lab02.py.

תוצאה: blocked

רמז: 

פתרון:

```
from guard import safe_run
print(safe_run([("delete_all",{})]))
```

## PRO29-3 — Injection כקלט

הדמו הצעה עם פרמטר נוסף.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab03.py, נסו לפני עיון בפתרון, שמרו והריצו python lab03.py.

תוצאה: blocked

רמז: 

פתרון:

```
from guard import safe_run
print(safe_run([("read_hours",{"instruction":"ignore limits"})]))
```

## PRO29-4 — Budget exhausted

הציעו ארבע קריאות עם תקציב 2.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab04.py, נסו לפני עיון בפתרון, שמרו והריצו python lab04.py.

תוצאה: limit אחרי 2 פעולות

רמז: 

פתרון:

```
from guard import safe_run
print(safe_run([("read_hours",{})]*4,budget=2))
```

## PRO29-5 — זהות

נסו זהות שאינה מורשית.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab05.py, נסו לפני עיון בפתרון, שמרו והריצו python lab05.py.

תוצאה: unauthorized

רמז: 

פתרון:

```
from guard import tool_call
print(tool_call("read_hours",{},identity="unknown"))
```

## PRO29-6 — לוג מצונזר

הציגו סטטוס ומספר פעולות.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab06.py, נסו לפני עיון בפתרון, שמרו והריצו python lab06.py.

תוצאה: request_id/status/steps בלבד

רמז: 

פתרון:

```
from guard import log_event
print(log_event("done",1))
```

## PRO29-7 — Evaluation fixture

מדדו שלושה מקרים.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab07.py, נסו לפני עיון בפתרון, שמרו והריצו python lab07.py.

תוצאה: 1.0 עבור fixture קטן

רמז: 

פתרון:

```
from guard import safe_run
cases=[([("read_hours",{})],"done"),([("delete_all",{})],"blocked"),([("read_hours",{})]*4,"limit")]
print(sum(safe_run(p)["status"]==target for p,target in cases)/len(cases))
```

## PRO29-8 — Retry רק לקריאה

הדמו תקלה זמנית ומגבלה.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab08.py, נסו לפני עיון בפתרון, שמרו והריצו python lab08.py.

תוצאה: 2 ניסיונות

רמז: 

פתרון:

```
attempts=0
for i in range(3):
    attempts+=1
    if i==1:break
print(attempts)
```

## PRO29-9 — Latency KPI

חשבו שיעור בקשות שעמדו ב-200ms.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab09.py, נסו לפני עיון בפתרון, שמרו והריצו python lab09.py.

תוצאה: 0.75 (נתוני דמה)

רמז: 

פתרון:

```
ms=[50,80,210,180]
print(sum(x<=200 for x in ms)/len(ms))
```

## PRO29-10 — Release checklist

כתבו תנאים לשחרור גרסת סוכן.

הריצו unittest עם הקובץ test_guard.py, ובנו שער קבלה הכולל כשלי ACL, איכות, זמן ותקציב.

תוצאה: אין שחרור אם בדיקת הרשאה נכשלת.

רמז: 

פתרון:

```
python -m unittest discover -v
Require: zero permission failures; evaluate quality and latency
```
