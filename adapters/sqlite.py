import sqlite3
import os

class SQLiteAdapter:
    def __init__(self, database):
        self.database = database

    def test_connection(self):
        try:
            conn = sqlite3.connect(self.database)
            conn.close()
            return True
        except Exception:
            return False

    def backup(self, backup_type):
        backup_file = f"{self.database}_backup.sql"
        os.system(f"sqlite3 {self.database} .dump > {backup_file}")
        return backup_file

    def restore(self, backup_file, selective=None):
        if selective:
            # selective: comma-separated table names
            tables = selective.split(',')
            for table in tables:
                # SQLite selective restore is not straightforward; this is a placeholder for table import
                # You may need to extract table-specific SQL from the backup file
                print(f"Selective restore for table {table} is not directly supported via sqlite3 CLI.")
                # Example: os.system(f"sqlite3 {self.database} < {backup_file}")
        else:
            os.system(f"sqlite3 {self.database} < {backup_file}")
        return True
