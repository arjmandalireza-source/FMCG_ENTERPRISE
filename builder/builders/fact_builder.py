from models.table import Table


class FactBuilder:

    def __init__(self, db, metadata):

        self.db = db
        self.metadata = metadata

    def create(self, table: Table):

        cols = []

        for c in table.columns:

            s = f"{c.name} {c.datatype}"

            if c.primary_key:
                s += " PRIMARY KEY"

            if not c.nullable:
                s += " NOT NULL"

            if c.unique:
                s += " UNIQUE"

            if c.default is not None:
                s += f" DEFAULT {c.default}"

            cols.append(s)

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

            unique = "UNIQUE" if idx.unique else ""

            self.db.execute(

                f"""

                CREATE {unique} INDEX IF NOT EXISTS {idx.name}

                ON {table.name}

                ({",".join(idx.columns)})

                """

            )