import mariadb

class Database:

    def __init__(self):
        self.config = {
            "user": "",
            "password": "",
            "host": "",
            "port": 3306,
            "database": "mi_bd"
        }

    def get_connection(self):
        return mariadb.connect(**self.config)
