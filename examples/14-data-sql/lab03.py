import sqlite3
db=sqlite3.connect(":memory:")
db.execute("CREATE TABLE books(id INTEGER PRIMARY KEY,title TEXT,team TEXT)")
db.executemany("INSERT INTO books VALUES(?,?,?)",[(1,"Moon","public"),(2,"Sun","private"),(3,"Star","public")])
db.execute("INSERT INTO books VALUES(?,?,?)",(4,"AI","public"))
print(db.execute("SELECT COUNT(*) FROM books").fetchone())
