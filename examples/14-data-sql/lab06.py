import sqlite3
db=sqlite3.connect(":memory:")
db.execute("CREATE TABLE books(id INTEGER PRIMARY KEY,title TEXT,team TEXT)")
db.executemany("INSERT INTO books VALUES(?,?,?)",[(1,"Moon","public"),(2,"Sun","private"),(3,"Star","public")])
db.execute("CREATE INDEX ix_team ON books(team)")
print(db.execute("EXPLAIN QUERY PLAN SELECT * FROM books WHERE team=?",("public",)).fetchall())
