class ViewBuilder:

    def __init__(self, db):

        self.db = db

    def create(self, name, sql):

        self.db.execute(

            f"""

            CREATE VIEW IF NOT EXISTS {name}

            AS

            {sql}

            """

        )