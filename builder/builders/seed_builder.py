class SeedBuilder:

    def __init__(self, db):

        self.db = db

    def insert(self, sql, rows):

        self.db.executemany(sql, rows)