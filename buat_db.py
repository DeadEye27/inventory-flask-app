import sqlite3

conn = sqlite3.connect(r'D:\Abid\Kuliah\Bootcamp_Pribadi\flask\gudang.db')
cursor = conn.cursor()

cursor.execute('''
            ALTER TABLE barang ADD COLUMN stok INTEGER DEFAULT 0
               ''')
# cursor.execute('''
#             CREATE TABLE IF NOT EXISTS barang (
#                 id INTEGER PRIMARY KEY AUTOINCREMENT,
#                 nama TEXT
#             )
#                ''')

conn.commit()
conn.close()
