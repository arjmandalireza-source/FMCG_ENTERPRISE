from pathlib import Path
import sqlite3
from dataclasses import dataclass
from typing import List


# =====================================================
# CONFIG
# =====================================================

ROOT = Path(r"E:\FMCG_ENTERPRISE")

DB_FILE = ROOT / "database" / "enterprise.db"

(ROOT / "database").mkdir(parents=True, exist_ok=True)
(ROOT / "metadata").mkdir(parents=True, exist_ok=True)
(ROOT / "reports").mkdir(parents=True, exist_ok=True)
(ROOT / "logs").mkdir(parents=True, exist_ok=True)


# =====================================================
# MODEL
# =====================================================

@dataclass
class Column:

    name: str
    datatype: str
    nullable: bool = True
    pk: bool = False


@dataclass
class Table:

    name: str
    columns: List[Column]


# =====================================================
# DATABASE BUILDER
# =====================================================

class DatabaseBuilder:

    def __init__(self):

        self.conn = sqlite3.connect(DB_FILE)
        self.cur = self.conn.cursor()

    def execute(self, sql):

        self.cur.execute(sql)

    def create_system_tables(self):

        self.execute("""
        CREATE TABLE IF NOT EXISTS system_information(

            id INTEGER PRIMARY KEY,

            system_name TEXT,

            version TEXT,

            created_at DATETIME DEFAULT CURRENT_TIMESTAMP

        )
        """)

        self.execute("""
        INSERT OR IGNORE INTO system_information
        (id,system_name,version)
        VALUES
        (1,'FMCG Enterprise','1.0')
        """)

        self.execute("""
        CREATE TABLE IF NOT EXISTS metadata_tables(

            table_name TEXT PRIMARY KEY,

            table_type TEXT,

            domain_name TEXT

        )
        """)

        self.execute("""
        CREATE TABLE IF NOT EXISTS metadata_columns(

            table_name TEXT,

            column_name TEXT,

            datatype TEXT

        )
        """)

    def register_table(self, table_type, domain, table):

        self.cur.execute("""

        INSERT OR IGNORE INTO metadata_tables

        VALUES(?,?,?)

        """,(table.name,table_type,domain))

        sql=[]

        for c in table.columns:

            line=c.name+" "+c.datatype

            if c.pk:
                line+=" PRIMARY KEY"

            if not c.nullable:
                line+=" NOT NULL"

            sql.append(line)

            self.cur.execute("""

            INSERT INTO metadata_columns

            VALUES(?,?,?)

            """,(table.name,c.name,c.datatype))

        create_sql=f"""

        CREATE TABLE IF NOT EXISTS {table.name}

        (

        {",".join(sql)}

        )

        """

        self.execute(create_sql)

    def build(self):

        self.create_system_tables()

        self.register_table(

            "Dimension",

            "Core",

            Table(

                "dim_company",

                [

                    Column("company_key","INTEGER",pk=True),

                    Column("company_code","TEXT"),

                    Column("company_name","TEXT"),

                    Column("country","TEXT"),

                    Column("currency","TEXT")

                ]

            )

        )

        self.register_table(

            "Dimension",

            "Sales",

            Table(

                "dim_branch",

                [

                    Column("branch_key","INTEGER",pk=True),

                    Column("branch_code","TEXT"),

                    Column("branch_name","TEXT")

                ]

            )

        )

        self.conn.commit()

        print("DATABASE READY")

        self.conn.close()


if __name__ == "__main__":

    DatabaseBuilder().build()