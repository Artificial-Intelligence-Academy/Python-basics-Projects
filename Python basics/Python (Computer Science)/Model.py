import sqlite3

class Model:
    connection = None
    df = None

    def __init__(self):
        self._saved = False
        self._create_table()

    @classmethod
    def get_table_name(cls):
        return cls.__name__.lower()

    @classmethod
    def get_columns(cls):
        columns = {}
        for key, value in cls.__dict__.items():
            if key.startswith('_') or key in ['df', 'connection']:
                continue
            if hasattr(value, '__repr__'):
                columns[key] = repr(value)
        return columns

    def _create_table(self):
        cols = ', '.join(f"{k} {v}" for k, v in self.get_columns().items())
        sql = f"CREATE TABLE IF NOT EXISTS {self.get_table_name()} (id INTEGER PRIMARY KEY AUTOINCREMENT"
        if cols:
            sql += f", {cols}"
        sql += ");"
        cursor = self.connection.cursor()
        cursor.execute(sql)
        self.connection.commit()
