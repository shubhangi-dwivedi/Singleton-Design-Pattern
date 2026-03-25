# NOTE: Singletons are not idiomatic in Python. In Python, modules
# themselves are singletons - they're only imported once. For shared
# resources, create a module-level instance instead of this pattern.

class DatabaseConnection:
    _instance=None

    def __new__(cls):
        if cls._instance is None:
            cls._instance=super().__new__(cls)

        return cls._instance

    def query(self, sql:str) -> None:
        #db operations
        pass

db = DatabaseConnection()
db.query("Select * from users")