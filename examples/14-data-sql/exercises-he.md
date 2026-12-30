# Data Engineering, SQL, PostgreSQL ו-MongoDB — 10 תרגילים

## PRO14-1 — SELECT

קראו את כל הטבלאות.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab01.py, נסו לפני עיון בפתרון, שמרו והריצו python lab01.py.

תוצאה: שלוש שורות

רמז: 

פתרון:

```
import sqlite3
db=sqlite3.connect(":memory:")
db.execute("CREATE TABLE books(id INTEGER PRIMARY KEY,title TEXT,team TEXT)")
db.executemany("INSERT INTO books VALUES(?,?,?)",[(1,"Moon","public"),(2,"Sun","private"),(3,"Star","public")])
print(db.execute("SELECT * FROM books").fetchall())
```

## PRO14-2 — WHERE

הציגו רק ציבוריים.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab02.py, נסו לפני עיון בפתרון, שמרו והריצו python lab02.py.

תוצאה: Moon, Star

רמז: 

פתרון:

```
import sqlite3
db=sqlite3.connect(":memory:")
db.execute("CREATE TABLE books(id INTEGER PRIMARY KEY,title TEXT,team TEXT)")
db.executemany("INSERT INTO books VALUES(?,?,?)",[(1,"Moon","public"),(2,"Sun","private"),(3,"Star","public")])
print(db.execute("SELECT title FROM books WHERE team=?",("public",)).fetchall())
```

## PRO14-3 — INSERT

הוסיפו ספר.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab03.py, נסו לפני עיון בפתרון, שמרו והריצו python lab03.py.

תוצאה: 4

רמז: 

פתרון:

```
import sqlite3
db=sqlite3.connect(":memory:")
db.execute("CREATE TABLE books(id INTEGER PRIMARY KEY,title TEXT,team TEXT)")
db.executemany("INSERT INTO books VALUES(?,?,?)",[(1,"Moon","public"),(2,"Sun","private"),(3,"Star","public")])
db.execute("INSERT INTO books VALUES(?,?,?)",(4,"AI","public"))
print(db.execute("SELECT COUNT(*) FROM books").fetchone())
```

## PRO14-4 — UPDATE

שנו כותרת.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab04.py, נסו לפני עיון בפתרון, שמרו והריצו python lab04.py.

תוצאה: New

רמז: 

פתרון:

```
import sqlite3
db=sqlite3.connect(":memory:")
db.execute("CREATE TABLE books(id INTEGER PRIMARY KEY,title TEXT,team TEXT)")
db.executemany("INSERT INTO books VALUES(?,?,?)",[(1,"Moon","public"),(2,"Sun","private"),(3,"Star","public")])
db.execute("UPDATE books SET title=? WHERE id=?",("New",1))
print(db.execute("SELECT title FROM books WHERE id=1").fetchone())
```

## PRO14-5 — JOIN

קשרו השאלה לספר.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab05.py, נסו לפני עיון בפתרון, שמרו והריצו python lab05.py.

תוצאה: Moon, Dana

רמז: 

פתרון:

```
import sqlite3
db=sqlite3.connect(":memory:")
db.execute("CREATE TABLE books(id INTEGER PRIMARY KEY,title TEXT,team TEXT)")
db.executemany("INSERT INTO books VALUES(?,?,?)",[(1,"Moon","public"),(2,"Sun","private"),(3,"Star","public")])
db.execute("CREATE TABLE loans(book_id INTEGER, person TEXT)")
db.execute("INSERT INTO loans VALUES(1,?)",("Dana",))
print(db.execute("SELECT books.title, loans.person FROM books JOIN loans ON books.id=loans.book_id").fetchall())
```

## PRO14-6 — INDEX

צרו אינדקס והציגו תוכנית שאילתה.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab06.py, נסו לפני עיון בפתרון, שמרו והריצו python lab06.py.

תוצאה: תוכנית ביצוע; במסד זעיר ייתכנו בחירות שונות

רמז: 

פתרון:

```
import sqlite3
db=sqlite3.connect(":memory:")
db.execute("CREATE TABLE books(id INTEGER PRIMARY KEY,title TEXT,team TEXT)")
db.executemany("INSERT INTO books VALUES(?,?,?)",[(1,"Moon","public"),(2,"Sun","private"),(3,"Star","public")])
db.execute("CREATE INDEX ix_team ON books(team)")
print(db.execute("EXPLAIN QUERY PLAN SELECT * FROM books WHERE team=?",("public",)).fetchall())
```

## PRO14-7 — Transaction

בצעו rollback.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab07.py, נסו לפני עיון בפתרון, שמרו והריצו python lab07.py.

תוצאה: 3

רמז: 

פתרון:

```
import sqlite3
db=sqlite3.connect(":memory:")
db.execute("CREATE TABLE books(id INTEGER PRIMARY KEY,title TEXT,team TEXT)")
db.executemany("INSERT INTO books VALUES(?,?,?)",[(1,"Moon","public"),(2,"Sun","private"),(3,"Star","public")])
db.commit()
db.execute("DELETE FROM books")
db.rollback()
print(db.execute("SELECT COUNT(*) FROM books").fetchone())
```

## PRO14-8 — CSV וניקוי

סננו קלט כפול וחסר.

פתחו את הטרמינל בתיקיית הפרק. פתחו את lab08.py, נסו לפני עיון בפתרון, שמרו והריצו python lab08.py.

תוצאה: שתי רשומות נקיות

רמז: 

פתרון:

```
import csv,io
rows=list(csv.DictReader(io.StringIO("id,title\n1,Moon\n1,Moon\n2,\n3,Star")))
clean={r["id"]:r for r in rows if r["title"].strip()}
print(list(clean.values()))
```

## PRO14-9 — PostgreSQL · אופציונלי

התחברו למסד מקומי.

אם הקונטיינר רץ, הריצו docker exec בתרמינל אחר. אחרת כתבו שאילתת SQL מקבילה.

תוצאה: מוצגת תוצאת SELECT 1.

רמז: 

פתרון:

```
docker exec -it ai-postgres psql -U postgres -c "SELECT 1;"
```

## PRO14-10 — MongoDB · אופציונלי

הכניסו מסמך וצרו חיפוש.

פתחו docker exec -it ai-mongo mongosh ואז את הפקודות.

תוצאה: המסמך מוחזר.

רמז: 

פתרון:

```
use course
db.books.insertOne({title:"Moon",team:"public"})
db.books.find({team:"public"})
```
