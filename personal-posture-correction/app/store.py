"""SQLite 저장. 영상은 남기지 않고 각도와 상태만 기록"""
import sqlite3
import threading


class Store:
    def __init__(self, path):
        self.lock = threading.Lock()
        self.db = sqlite3.connect(path, check_same_thread=False)
        self.db.executescript("""
            CREATE TABLE IF NOT EXISTS sample(ts REAL NOT NULL, status TEXT NOT NULL, neck REAL, torso REAL);
            CREATE TABLE IF NOT EXISTS alert(ts REAL NOT NULL, type TEXT NOT NULL);
            CREATE INDEX IF NOT EXISTS idx_sample_ts ON sample(ts);
        """)

    def save(self, m):
        with self.lock, self.db:
            self.db.execute("INSERT INTO sample VALUES (?,?,?,?)", (m["ts"], m["status"], m["neck"], m["torso"]))
            self.db.executemany("INSERT INTO alert VALUES (?,?)", [(m["ts"], a) for a in m["alerts"]])

    def summary(self, since=0):
        with self.lock:
            total, good = self.db.execute(
                "SELECT COUNT(*), SUM(status='GOOD') FROM sample WHERE ts>=? AND status!='AWAY'", (since,)).fetchone()
            alerts = self.db.execute("SELECT COUNT(*) FROM alert WHERE ts>=?", (since,)).fetchone()[0]
        return {"alerts": alerts, "good_ratio": round(good / total, 3) if total else None}
