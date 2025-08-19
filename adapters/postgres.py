import psycopg2
import os

class PostgresAdapter:
    def __init__(self, host, port, user, password, database):
        self.host = host
        self.port = port
        self.user = user
        self.password = password
        self.database = database

    def test_connection(self):
        try:
            conn = psycopg2.connect(
                host=self.host,
                port=self.port,
                user=self.user,
                password=self.password,
                database=self.database
            )
            conn.close()
            return True
        except Exception:
            return False

    def backup(self, backup_type):
        backup_file = f"{self.database}_backup.sql"
        os.system(f"PGPASSWORD={self.password} pg_dump -h {self.host} -p {self.port} -U {self.user} {self.database} > {backup_file}")
        return backup_file

    def restore(self, backup_file, selective=None):
        if selective:
            # selective: comma-separated table names
            tables = selective.split(',')
            for table in tables:
                os.system(f"PGPASSWORD={self.password} psql -h {self.host} -p {self.port} -U {self.user} -d {self.database} -c '\copy {table} FROM {backup_file}'")
        else:
            os.system(f"PGPASSWORD={self.password} psql -h {self.host} -p {self.port} -U {self.user} {self.database} < {backup_file}")
        return True
