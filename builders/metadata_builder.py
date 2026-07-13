from pathlib import Path
import sqlite3

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "database" / "enterprise_fmcg.db"

conn = sqlite3.connect(DB)
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS metadata_tables(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    table_name TEXT UNIQUE,
    module_name TEXT,
    description TEXT,
    enabled INTEGER DEFAULT 1
)
""")

tables = [

("dim_customer","Sales","Customers"),
("dim_product","Sales","Products"),
("dim_employee","HR","Employees"),
("dim_warehouse","Warehouse","Warehouses"),
("dim_supplier","Procurement","Suppliers"),
("fact_sales","Sales","Sales"),
("fact_inventory","Warehouse","Inventory"),
("fact_payment","Finance","Payments"),
("fact_returns","Sales","Returns"),
("fact_visit","Sales","Visits")

]

cur.executemany("""

INSERT OR IGNORE INTO metadata_tables
(table_name,module_name,description)

VALUES(?,?,?)

""",tables)

conn.commit()

print("\nMetadata Tables\n")

for r in cur.execute("SELECT * FROM metadata_tables"):
    print(r)

conn.close()