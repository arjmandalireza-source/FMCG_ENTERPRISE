from models.table import Table


class DimensionBuilder:

    def __init__(self, db, metadata):
        self.db = db
        self.metadata = metadata

    def create(self, table: Table):

        cols = []

        for c in table.columns:

            col = f"{c.name} {c.datatype}"

            if c.primary_key:
                col += " PRIMARY KEY"

            if not c.nullable:
                col += " NOT NULL"

            if c.unique:
                col += " UNIQUE"

            if c.default is not None:
                col += f" DEFAULT {c.default}"

            cols.append(col)

        for fk in table.foreign_keys:
            cols.append(
                f"FOREIGN KEY({fk.column}) REFERENCES {fk.ref_table}({fk.ref_column})"
            )

        sql = f"""
CREATE TABLE IF NOT EXISTS {table.name}
(
{",".join(cols)}
)
"""

        self.db.execute(sql)

        self.metadata.register(table)

        for idx in table.indexes:

            u = "UNIQUE" if idx.unique else ""

            sql = f"""
CREATE {u} INDEX IF NOT EXISTS {idx.name}
ON {table.name}
({",".join(idx.columns)})
"""

            self.db.execute(sql)