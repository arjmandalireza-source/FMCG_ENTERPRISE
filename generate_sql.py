from pathlib import Path
import yaml

ROOT = Path(__file__).parent

mods = yaml.safe_load(
    open(ROOT / "metadata" / "enterprise_modules.yaml", encoding="utf-8")
)

sql_file = ROOT / "reports" / "enterprise_schema.sql"

with open(sql_file, "w", encoding="utf-8") as f:

    for module, info in mods["modules"].items():

        # Dimension Tables
        for i in range(1, info["dimensions"] + 1):

            table = f"dim_{module}_{i:03}"

            f.write(f"""CREATE TABLE IF NOT EXISTS {table} (
    id INTEGER PRIMARY KEY,
    code TEXT,
    name TEXT,
    status TEXT,
    created_at TEXT,
    updated_at TEXT
);

""")

        # Fact Tables
        for i in range(1, info["facts"] + 1):

            table = f"fact_{module}_{i:03}"

            f.write(f"""CREATE TABLE IF NOT EXISTS {table} (
    id INTEGER PRIMARY KEY,
    transaction_date TEXT,
    amount REAL,
    created_at TEXT,
    updated_at TEXT
);

""")

print("=" * 60)
print("SQL FILE GENERATED")
print(sql_file)
print("=" * 60)