import mysql.connector
import os

class MySQLAdapter:
    def __init__(self, host, port, user, password, database):
        self.host = host
        self.port = port
        self.user = user
        self.password = password
        self.database = database

    def test_connection(self):
        try:
            conn = mysql.connector.connect(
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
        os.system(f"mysqldump -h {self.host} -P {self.port} -u {self.user} -p{self.password} {self.database} > {backup_file}")
        return backup_file

    def restore(self, backup_file, selective=None):
        if selective:
            tables = ' '.join(selective.split(','))
            os.system(f"mysql -h {self.host} -P {self.port} -u {self.user} -p{self.password} {self.database} < {backup_file} --tables {tables}")
        else:
            os.system(f"mysql -h {self.host} -P {self.port} -u {self.user} -p{self.password} {self.database} < {backup_file}")
        return True
