import sqlite3


class Database:

    def __init__(self, db):

        self.conn = sqlite3.connect(db)
        self.cur = self.conn.cursor()

    def execute(self, sql, params=None):

        if params is None:
            self.cur.execute(sql)
        else:
            self.cur.execute(sql, params)

    def executemany(self, sql, rows):

        self.cur.executemany(sql, rows)

    def fetchone(self):

        return self.cur.fetchone()

    def fetchall(self):

        return self.cur.fetchall()

    def commit(self):

        self.conn.commit()

    def rollback(self):

        self.conn.rollback()

    def close(self):

        self.conn.close()