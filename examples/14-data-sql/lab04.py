import sqlite3
db=sqlite3.connect(":memory:")
db.execute("CREATE TABLE books(id INTEGER PRIMARY KEY,title TEXT,team TEXT)")
db.executemany("INSERT INTO books VALUES(?,?,?)",[(1,"Moon","public"),(2,"Sun","private"),(3,"Star","public")])
db.execute("UPDATE books SET title=? WHERE id=?",("New",1))
print(db.execute("SELECT title FROM books WHERE id=1").fetchone())
