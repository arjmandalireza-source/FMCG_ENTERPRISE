from pathlib import Path
import sqlite3

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "database" / "enterprise_fmcg.db"

conn = sqlite3.connect(DB)
cur = conn.cursor()

rows = cur.execute("""
SELECT table_name
FROM metadata_tables
ORDER BY table_name
""").fetchall()

print("=" * 60)
print("NEXT TABLES TO GENERATE")
print("=" * 60)

for row in rows:
    print(row[0])

conn.close()