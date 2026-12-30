import sqlite3
db=sqlite3.connect(":memory:")
db.execute("CREATE TABLE books(id INTEGER PRIMARY KEY,title TEXT,team TEXT)")
db.executemany("INSERT INTO books VALUES(?,?,?)",[(1,"Moon","public"),(2,"Sun","private"),(3,"Star","public")])
db.execute("CREATE TABLE loans(book_id INTEGER, person TEXT)")
db.execute("INSERT INTO loans VALUES(1,?)",("Dana",))
print(db.execute("SELECT books.title, loans.person FROM books JOIN loans ON books.id=loans.book_id").fetchall())
