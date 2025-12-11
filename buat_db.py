import sqlite3

conn = sqlite3.connect('gudang.db')
cursor = conn.cursor()

cursor.execute('''
            CREATE TABLE IF NOT EXISTS barang (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nama TEXT
            )
               ''')

conn.commit()
conn.close()
