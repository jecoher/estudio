import sqlite3

def conectar(file='database.db'):
    conn = sqlite3.connect(file)
    cursor = conn.cursor()
    cursor.execute('PRAGMA foreign_keys = ON')
    return conn, cursor