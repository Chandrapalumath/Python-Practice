import sqlite3

class UserRepository:
    def __init__(self, connection: sqlite3.Connection):
        self.connection = connection

    def create_table(self):
        query = "CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT)"
        self.connection.execute(query)
        self.connection.commit()

    def add_user(self, name: str):
        query = "INSERT INTO users (name) VALUES (?)"
        cursor = self.connection.execute(query, (name,))
        self.connection.commit()
        return cursor.lastrowid

    def get_user_by_id(self, user_id: int):
        query = "SELECT id, name FROM users WHERE id = ?"
        cursor = self.connection.execute(query, (user_id,))
        return cursor.fetchone()
