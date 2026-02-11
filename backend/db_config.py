import sqlite3

def get_connection():
    conn = sqlite3.connect("status_drafter.db")
    return conn
