from pathlib import Path
import sqlite3

ROOT = Path(__file__).resolve().parent.parent
DB_DIR = ROOT / "database"
DB_DIR.mkdir(exist_ok=True)

DB_FILE = DB_DIR / "enterprise_fmcg.db"

conn = sqlite3.connect(DB_FILE)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS system_info(
    id INTEGER PRIMARY KEY,
    company_name TEXT,
    country TEXT,
    version TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")

cursor.execute("""
INSERT INTO system_info(company_name,country,version)
SELECT
'Enterprise FMCG',
'Global',
'1.0'
WHERE NOT EXISTS(
SELECT *
FROM system_info
);
""")

conn.commit()

print("="*60)
print("DATABASE CREATED")
print(DB_FILE)
print("="*60)

cursor.execute("SELECT * FROM system_info")

for row in cursor.fetchall():
    print(row)

conn.close()