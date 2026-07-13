from pathlib import Path
import sqlite3
import yaml

ROOT = Path(__file__).parent
DB = ROOT / "database" / "enterprise_fmcg.db"
MODEL = ROOT / "metadata" / "enterprise_model.yaml"

with open(MODEL, "r", encoding="utf-8") as f:
    model = yaml.safe_load(f)

FACT_DOMAINS = {
    "sales",
    "distribution",
    "inventory",
    "procurement",
    "finance",
    "production"
}

conn = sqlite3.connect(DB)
cur = conn.cursor()

# حذف تمام جداول قبلی
tables = cur.execute("""
SELECT name
FROM sqlite_master
WHERE type='table'
AND name NOT LIKE 'sqlite_%'
""").fetchall()

for (t,) in tables:
    cur.execute(f'DROP TABLE IF EXISTS "{t}"')

conn.commit()

for domain, data in model["domains"].items():

    for entity in data["entities"]:

        prefix = "fact" if domain in FACT_DOMAINS else "dim"

        table = f"{prefix}_{entity}"

        if prefix == "dim":

            sql = f"""
CREATE TABLE {table}
(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    code TEXT,
    name TEXT,
    status TEXT,
    created_at TEXT,
    updated_at TEXT
)
"""

        else:

            sql = f"""
CREATE TABLE {table}
(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    document_no TEXT,
    transaction_date TEXT,
    amount REAL,
    status TEXT,
    created_at TEXT,
    updated_at TEXT
)
"""

        cur.execute(sql)

conn.commit()

rows = cur.execute("""
SELECT name
FROM sqlite_master
WHERE type='table'
ORDER BY name
""").fetchall()

print("=" * 70)
print("TOTAL TABLES:", len(rows))
print("=" * 70)

for r in rows:
    print(r[0])

conn.close()