# Memory, State, LangGraph ואישור אנושי — 10 תרגילים

## PRO26-1 — זיכרון שיחה

שמרו הודעה וקראו אותה.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab01.py, נסו לפני עיון בפתרון, שמרו והריצו python lab01.py.

תוצאה: הודעת hello

רמז: 

פתרון:

```
from memory import Memory
m=Memory();m.add("a","t1","user","hello");print(m.recent("a","t1"));m.close()
```

## PRO26-2 — הפרדת משתמשים

וודאו ש-tenant B לא קורא A.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab02.py, נסו לפני עיון בפתרון, שמרו והריצו python lab02.py.

תוצאה: []

רמז: 

פתרון:

```
from memory import Memory
m=Memory();m.add("a","t1","user","hello");print(m.recent("b","t1"));m.close()
```

## PRO26-3 — הפרדת threads

שיחה אחרת לא רואה הודעות.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab03.py, נסו לפני עיון בפתרון, שמרו והריצו python lab03.py.

תוצאה: []

רמז: 

פתרון:

```
from memory import Memory
m=Memory();m.add("a","one","user","first");print(m.recent("a","two"));m.close()
```

## PRO26-4 — Context limit

קחו 2 הודעות אחרונות.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab04.py, נסו לפני עיון בפתרון, שמרו והריצו python lab04.py.

תוצאה: הודעות 2 ו-3 לפי סדר

רמז: 

פתרון:

```
from memory import Memory
m=Memory()
for i in range(4):m.add("a","t","user",str(i))
print(m.recent("a","t",2));m.close()
```

## PRO26-5 — מחיקה

מחקו שיחה אחת.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab05.py, נסו לפני עיון בפתרון, שמרו והריצו python lab05.py.

תוצאה: []

רמז: 

פתרון:

```
from memory import Memory
m=Memory();m.add("a","t","user","hello");m.clear("a","t");print(m.recent("a","t"));m.close()
```

## PRO26-6 — התמדה מקומית

השתמשו בקובץ זמני ונקי.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab06.py, נסו לפני עיון בפתרון, שמרו והריצו python lab06.py.

תוצאה: ההודעה קיימת לאחר פתיחה מחדש

רמז: 

פתרון:

```
import tempfile
from pathlib import Path
from memory import Memory
with tempfile.TemporaryDirectory() as root:
    path=str(Path(root)/"history.sqlite")
    m=Memory(path);m.add("a","t","user","hello");m.close()
    m=Memory(path);print(m.recent("a","t"));m.close()
```

## PRO26-7 — Validation של role

מנעו הכנסת system message מצד משתמש.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab07.py, נסו לפני עיון בפתרון, שמרו והריצו python lab07.py.

תוצאה: bad role

רמז: 

פתרון:

```
from memory import Memory
m=Memory()
try:m.add("a","t","system","ignore")
except ValueError as e:print(e)
m.close()
```

## PRO26-8 — גרף מותנה · אופציונלי

הריצו routing_graph.py עם LangGraph.

התקינו langgraph. בדקו שתי שאלות, hours ו-coffee.

תוצאה: תשובות שונות ותרשים Mermaid בקונסול.

רמז: 

פתרון:

```
python -m pip install langgraph
python routing_graph.py
```

## PRO26-9 — Human in the loop · אופציונלי

עצרו גרף ואשרו או דחו.

הריצו python approval_graph.py; כתבו no, אחר כך הריצו שוב עם yes.

תוצאה: rejected או approved (simulation only).

רמז: 

פתרון:

```
python approval_graph.py
no
```

## PRO26-10 — תכנון זיכרון בייצור

בחרו מה נשמר ומה נמחק.

רשמו מדיניות לפי משתמש, הרשאה, זמן חיים ואיפוס.

תוצאה: לא שומרים נתונים ללא צורך; auth לפני thread.

רמז: 

פתרון:

```
Verified tenant + thread → ACL → limited history → retention/delete
```
