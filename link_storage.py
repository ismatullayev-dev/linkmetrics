import sqlite3
from contextlib import closing

class LinkStore:
    def __init__(self, path):
        self.path = path
        with closing(self.connect()) as db, db:
            db.execute("CREATE TABLE IF NOT EXISTS links (alias TEXT PRIMARY KEY, url TEXT NOT NULL, created TEXT DEFAULT CURRENT_TIMESTAMP)")
            db.execute("CREATE TABLE IF NOT EXISTS clicks (id INTEGER PRIMARY KEY, alias TEXT REFERENCES links(alias), clicked TEXT DEFAULT CURRENT_TIMESTAMP)")
    def connect(self):
        db = sqlite3.connect(self.path)
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA foreign_keys=ON")
        return db
    def add(self, alias, url):
        with closing(self.connect()) as db, db:
            try:
                db.execute("INSERT INTO links(alias,url) VALUES (?,?)", (alias,url))
            except sqlite3.IntegrityError:
                return False
            return True
    def visit(self, alias):
        with closing(self.connect()) as db, db:
            row = db.execute("SELECT url FROM links WHERE alias=?", (alias,)).fetchone()
            if row is None:
                return None
            db.execute("INSERT INTO clicks(alias) VALUES (?)", (alias,))
            return row["url"]
    def stats(self, alias):
        with closing(self.connect()) as db:
            row = db.execute("SELECT * FROM links WHERE alias=?", (alias,)).fetchone()
            if row is None:
                return None
            daily = db.execute("SELECT substr(clicked,1,10) AS day,count(*) AS clicks FROM clicks WHERE alias=? GROUP BY day ORDER BY day", (alias,)).fetchall()
            return {**dict(row), "clicks":sum(r["clicks"] for r in daily), "daily":[dict(r) for r in daily]}
