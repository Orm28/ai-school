# Python מקצועי, OOP, SOLID ו-TDD — 10 תרגילים

## PRO12-1 — מחלקה ואובייקט

צרו ספר עם כותרת.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab01.py, נסו לפני עיון בפתרון, שמרו והריצו python lab01.py.

תוצאה: AI School

רמז: 

פתרון:

```
class Book:
    def __init__(self,title):
        self.title=title
b=Book("AI School")
print(b.title)
```

## PRO12-2 — Dataclass

שמרו מסמך עם מזהה וטקסט.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab02.py, נסו לפני עיון בפתרון, שמרו והריצו python lab02.py.

תוצאה: Doc עם id וטקסט

רמז: 

פתרון:

```
from dataclasses import dataclass
@dataclass
class Doc:
    id: str
    text: str
print(Doc("a","hello"))
```

## PRO12-3 — הרכבה במקום ירושה

חברו מנוע חיפוש לשירות.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab03.py, נסו לפני עיון בפתרון, שמרו והריצו python lab03.py.

תוצאה: doc-AI

רמז: 

פתרון:

```
class Retriever:
    def find(self,q): return ["doc-"+q]
class Service:
    def __init__(self,retriever): self.retriever=retriever
    def ask(self,q): return self.retriever.find(q)
print(Service(Retriever()).ask("AI"))
```

## PRO12-4 — ירושה וחוזה

צרו מימוש מקומי של ממשק חיפוש.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab04.py, נסו לפני עיון בפתרון, שמרו והריצו python lab04.py.

תוצאה: ['book']

רמז: 

פתרון:

```
from abc import ABC, abstractmethod
class Search(ABC):
    @abstractmethod
    def find(self,q: str) -> list[str]: ...
class Local(Search):
    def find(self,q: str) -> list[str]: return [q]
print(Local().find("book"))
```

## PRO12-5 — חריגה וולידציה

טפלו בקלט ריק.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab05.py, נסו לפני עיון בפתרון, שמרו והריצו python lab05.py.

תוצאה: empty

רמז: 

פתרון:

```
def validate(q: str) -> str:
    if not q.strip(): raise ValueError("empty")
    return q.strip()
try: print(validate(" "))
except ValueError as e: print(e)
```

## PRO12-6 — Debugging

תקנו שגיאת off-by-one.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab06.py, נסו לפני עיון בפתרון, שמרו והריצו python lab06.py.

תוצאה: A B C; הציבו breakpoint בלולאה

רמז: range אינו כולל את הגבול העליון

פתרון:

```
books=["A","B","C"]
for i in range(len(books)):
    print(books[i])
```

## PRO12-7 — בדיקת יחידה

כתבו assert לפונקציית נרמול.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab07.py, נסו לפני עיון בפתרון, שמרו והריצו python lab07.py.

תוצאה: pass

רמז: 

פתרון:

```
def normalize(s): return s.strip().lower()
assert normalize("  AI ")=="ai"
print("pass")
```

## PRO12-8 — TDD עם unittest

בדקו תחזית בסיסית וקלט חסר.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab08.py, נסו לפני עיון בפתרון, שמרו והריצו python lab08.py.

תוצאה: 2 tests OK

רמז: 

פתרון:

```
import unittest
def answer(q): return "known" if q=="hours" else "unknown"
class Tests(unittest.TestCase):
    def test_known(self): self.assertEqual(answer("hours"),"known")
    def test_missing(self): self.assertEqual(answer("coffee"),"unknown")
if __name__=="__main__": unittest.main()
```

## PRO12-9 — Async

הריצו שתי פעולות I/O מדומות במקביל.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab09.py, נסו לפני עיון בפתרון, שמרו והריצו python lab09.py.

תוצאה: [1, 2]

רמז: 

פתרון:

```
import asyncio
async def work(n):
    await asyncio.sleep(.01)
    return n
async def main():
    print(await asyncio.gather(work(1),work(2)))
asyncio.run(main())
```

## PRO12-10 — Git ו-Code Review

צרו שינוי קטן ובדקו diff.

בתיקיית תרגול נפרדת, התקינו Git. צרו README, בצעו git init ו-commit ראשון, ואז שנו שורה.

תוצאה: git diff מציג שינוי; רק לאחר בדיקה בצעו commit.

רמז: אם אין זהות Git, הגדירו פרטי commit מתאימים.

פתרון:

```
git init
git add README.md
git commit -m "Initial"
git switch -c fix/readme
# edit README.md
git diff
git add README.md
git commit -m "Clarify README"
```
