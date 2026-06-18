import mysql.connector
from config import db_config

def get_connection():
    return mysql.connector.connect(**db_config)

class UserDB:
    def __init__(self):
        self.conn = get_connection()

    def add_user(self, user_id, name):
        cursor = self.conn.cursor()
        cursor.execute("INSERT INTO users (id, name) VALUES (%s,%s)", (user_id, name))
        self.conn.commit()

    def delete_user(self, user_id):
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM users WHERE id=%s", (user_id,))
        self.conn.commit()

    def list_users(self):
        cursor = self.conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users")
        return cursor.fetchall()
