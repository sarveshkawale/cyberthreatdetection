import sqlite3

DB_PATH = "database/threats.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS threat_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            failed_login INTEGER,
            high_traffic INTEGER,
            suspicious_ip INTEGER,
            threat_probability REAL,
            risk_level TEXT,
            recommendation TEXT
        )
    """)
    conn.commit()
    conn.close()

def insert_log(data):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO threat_logs 
        (failed_login, high_traffic, suspicious_ip, threat_probability, risk_level, recommendation)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        data["failed_login"],
        data["high_traffic"],
        data["suspicious_ip"],
        data["threat_probability"],
        data["risk_level"],
        data["recommendation"]
    ))
    conn.commit()
    conn.close()

def fetch_history(limit=20):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT timestamp, threat_probability 
        FROM threat_logs 
        ORDER BY timestamp DESC LIMIT ?
    """, (limit,))
    rows = cursor.fetchall()
    conn.close()
    return rows
