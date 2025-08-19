import pymongo
import os

class MongoAdapter:
    def __init__(self, host, port, user, password, database):
        self.host = host
        self.port = port
        self.user = user
        self.password = password
        self.database = database

    def test_connection(self):
        try:
            client = pymongo.MongoClient(
                host=self.host,
                port=self.port,
                username=self.user,
                password=self.password,
                authSource=self.database
            )
            client.server_info()
            return True
        except Exception:
            return False

    def backup(self, backup_type):
        backup_file = f"{self.database}_backup"
        os.system(f"mongodump --host {self.host} --port {self.port} --username {self.user} --password {self.password} --db {self.database} --out {backup_file}")
        return backup_file

    def restore(self, backup_file, selective=None):
        if selective:
            # selective: comma-separated collection names
            collections = selective.split(',')
            for coll in collections:
                os.system(f"mongorestore --host {self.host} --port {self.port} --username {self.user} --password {self.password} --db {self.database} --collection {coll} {backup_file}/{self.database}/{coll}.bson")
        else:
            os.system(f"mongorestore --host {self.host} --port {self.port} --username {self.user} --password {self.password} --db {self.database} {backup_file}")
        return True
