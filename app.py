from flask import Flask, render_template, request, redirect
import sqlite3
# 1. Inisialisasi Aplikasi (Merekut pelayan)
app = Flask(__name__)

def ambil_data_gudang():
    conn = sqlite3.connect('gudang.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM barang")
    data = cursor.fetchall()
    conn.close()
    return data

def tambah_ke_db(nama, stok_barang):
    conn = sqlite3.connect('gudang.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO barang (nama, stok) VALUES (?, ?)", (nama,stok_barang))
    conn.commit()
    conn.close()

def hapus_dari_db(id_barang):
    conn = sqlite3.connect('gudang.db')
    cursor = conn.cursor()
    cursor.execute("DELETE FROM barang Where id = ?", (id_barang,))
    conn.commit()
    conn.close()
    
def ambil_satu_barang(id_barang):
    conn = sqlite3.connect('gudang.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM barang WHERE id = ?", (id_barang,))
    data = cursor.fetchone()
    conn.close()
    return data

def update_barang(id_barang, nama_baru, stok_baru):
    conn = sqlite3.connect('gudang.db')
    cursor = conn.cursor()
    cursor.execute("UPDATE barang SET nama = ?, stok = ? WHERE id = ?", (nama_baru, stok_baru, id_barang))
    conn.commit()
    conn.close()

# 2. Membuat Route (Menentukan Alamat Meja)
# Tanda '/' artinnya Halaman Utama (Home)
@app.route('/')
def halaman_utama():
    # 1. Koki mengambil bahan dari kulkas (DB)
    stok = ambil_data_gudang()
    return render_template('index.html', daftar_barang = stok)

@app.route('/tambah', methods=['POST'])
def tambah_barang_via_web():
    # 1. Ambil Data yang diketik user di HTML tadi (name = nama_barang)
    nama_baru = request.form['nama_barang']
    stok_baru = request.form['stok_barang']
    
    # 2. Validasi Sederhana 
    # kalau tidak kosong kita simpan
    if nama_baru :
        if stok_baru :  
            tambah_ke_db(nama_baru, stok_baru)
    
    # 3. Setelah simpan, lanjut redirect ke halaman utama
    return redirect('/')

@app.route('/hapus/<int:id_barang>', methods=['POST'])
def hapus_barang(id_barang):
    hapus_dari_db(id_barang)
    return redirect('/')
    
@app.route('/edit/<int:id_barang>')
def hal_edit(id_barang):
    data = ambil_satu_barang(id_barang)
    return render_template('edit.html', data_barang=data)

@app.route('/proses_edit/<int:id_barang>', methods=['POST'])
def proses_edit(id_barang):
    nama_baru = request.form['nama_baru']
    stok_baru = request.form['stok_baru']
    update_barang(id_barang, nama_baru, stok_baru)
    return redirect('/')

# 3. Menghidupkan Server
if __name__ == '__main__':
    app.run(debug=True)