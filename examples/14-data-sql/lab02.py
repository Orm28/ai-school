import sqlite3
db=sqlite3.connect(":memory:")
db.execute("CREATE TABLE books(id INTEGER PRIMARY KEY,title TEXT,team TEXT)")
db.executemany("INSERT INTO books VALUES(?,?,?)",[(1,"Moon","public"),(2,"Sun","private"),(3,"Star","public")])
print(db.execute("SELECT title FROM books WHERE team=?",("public",)).fetchall())
