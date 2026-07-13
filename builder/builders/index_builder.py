class IndexBuilder:

    def __init__(self, db):

        self.db = db

    def create(self, table, name, columns, unique=False):

        u = "UNIQUE" if unique else ""

        self.db.execute(

            f"""

            CREATE {u} INDEX IF NOT EXISTS {name}

            ON {table}

            ({",".join(columns)})

            """

        )