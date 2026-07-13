












from models.table import Table


class MetadataBuilder:

    def __init__(self, db):
        self.db = db

    def create(self):

        self.db.execute("""
CREATE TABLE IF NOT EXISTS metadata_tables(
table_name TEXT PRIMARY KEY,
table_type TEXT,
domain_name TEXT
)
""")

        self.db.execute("""
CREATE TABLE IF NOT EXISTS metadata_columns(
table_name TEXT,
column_name TEXT,
datatype TEXT,
nullable INTEGER,
primary_key INTEGER,
unique_key INTEGER
)
""")

    def register(self, table: Table):

        self.db.execute(
"""
INSERT OR REPLACE INTO metadata_tables
(table_name,table_type,domain_name)
VALUES(?,?,?)
""",
(table.name, table.table_type, table.domain)
)

        for c in table.columns:

            self.db.execute(
"""
INSERT INTO metadata_columns
(table_name,column_name,datatype,nullable,primary_key,unique_key)
VALUES(?,?,?,?,?,?)
""",
(
table.name,
c.name,
c.datatype,
int(c.nullable),
int(c.primary_key),
int(c.unique)
)
)
