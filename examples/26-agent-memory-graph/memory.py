import sqlite3,json
class Memory:
    def __init__(self,path=":memory:"):
        self.db=sqlite3.connect(path)
        self.db.execute("CREATE TABLE IF NOT EXISTS history(tenant TEXT, thread TEXT, seq INTEGER PRIMARY KEY AUTOINCREMENT, role TEXT, text TEXT)")
    def add(self,tenant,thread,role,text):
        if role not in ("user","assistant"):raise ValueError("bad role")
        self.db.execute("INSERT INTO history(tenant,thread,role,text) VALUES(?,?,?,?)",(tenant,thread,role,text[:500]))
        self.db.commit()
    def recent(self,tenant,thread,limit=4):
        limit=max(1,min(limit,10))
        rows=self.db.execute("SELECT role,text FROM history WHERE tenant=? AND thread=? ORDER BY seq DESC LIMIT ?",(tenant,thread,limit)).fetchall()
        return [{"role":role,"content":text} for role,text in reversed(rows)]
    def clear(self,tenant,thread):
        self.db.execute("DELETE FROM history WHERE tenant=? AND thread=?",(tenant,thread))
        self.db.commit()
    def close(self):self.db.close()
