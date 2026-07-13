from pathlib import Path
import sqlite3
import yaml

ROOT = Path(__file__).parent

DB = ROOT / "database" / "enterprise_fmcg.db"

META = ROOT / "metadata" / "fields.yaml"

with open(META, "r", encoding="utf-8") as f:
    meta = yaml.safe_load(f)

conn = sqlite3.connect(DB)
cur = conn.cursor()

for table, info in meta["tables"].items():

    sql = f"CREATE TABLE IF NOT EXISTS {table} (\n"

    cols = []

    for field in info["fields"]:
        k, v = list(field.items())[0]
        cols.append(f"{k} {v}")

    sql += ",\n".join(cols)

    sql += "\n);"

    cur.execute(sql)

conn.commit()

print("=" * 70)

print("DATABASE GENERATED")

print("=" * 70)

rows = cur.execute("""

SELECT name

FROM sqlite_master

WHERE type='table'

ORDER BY name

""").fetchall()

for r in rows:
    print(r[0])

conn.close()