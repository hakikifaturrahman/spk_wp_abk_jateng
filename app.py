from flask import Flask, render_template, jsonify, request, session, redirect, url_for, flash
import pandas as pd
from functools import wraps
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = 'super_secret_spk_key' # Required for session

DATABASE = 'users.db'

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# Inisialisasi database saat aplikasi dimulai
init_db()

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Silakan login terlebih dahulu untuk mengakses halaman ini.', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function


def load_data_jateng_spk():
    try:
        # Membaca file data jumlah disabilitas Jateng 2024
        df = pd.read_excel('jumlah-penyandang-disabilitas-usia-sekolah-tahun-2024.xlsx')
        
        # Bersihkan data
        df = df.dropna(subset=['nmkab'])
        df['usia'] = pd.to_numeric(df['usia'], errors='coerce').fillna(0)
        
        # Agregasi data C1 (Keseluruhan)
        agregat_total = df.groupby(['nmkab', 'jns_kel'])['jumlah'].sum().reset_index()
        
        # Agregasi data C2 (Usia Rawan Putus Sekolah: 15-18 tahun)
        df_rawan = df[(df['usia'] >= 15) & (df['usia'] <= 18)]
        agregat_rawan = df_rawan.groupby(['nmkab'])['jumlah'].sum().reset_index()
        
        # Dictionary penyimpan C2
        dict_rawan = {}
        for _, row in agregat_rawan.iterrows():
            dict_rawan[row['nmkab'].strip()] = int(row['jumlah'])
            
        # Rekonstruksi struktur data
        db_kabupaten = {}
        for index, row in agregat_total.iterrows():
            kab = row['nmkab'].strip()
            jk = row['jns_kel'].strip()
            jumlah = int(row['jumlah'])
            
            if kab not in db_kabupaten:
                db_kabupaten[kab] = {
                    'nama': kab,
                    'total_laki': 0,
                    'total_perempuan': 0,
                    'c1_total': 0,
                    'c2_rawan': dict_rawan.get(kab, 1) # kasih nilai default 1 jika tidak ada agar pangkat tidak error
                }
            
            if jk.lower() == 'laki-laki':
                db_kabupaten[kab]['total_laki'] += jumlah
            elif jk.lower() == 'perempuan':
                db_kabupaten[kab]['total_perempuan'] += jumlah
                
            db_kabupaten[kab]['c1_total'] += jumlah
            
        data_final = list(db_kabupaten.values())
        return data_final
    except Exception as e:
        print("Gagal membaca file excel:", e)
        return []

def hitung_wp(data):
    # Kriteria 1 (Risk Factor): Total Siswa ABK -> Bobot 5
    # Kriteria 2 (Risk Factor): Siswa Usia Rawan (15-18 Th) -> Bobot 3
    bobot = {'c1': 5, 'c2': 3}
    total_bobot = bobot['c1'] + bobot['c2']
    
    # Karena kita mencari "Tingkat Risiko" (Risk Paling Tinggi = Nilai Maksimal), 
    # maka sifat komponen diperlakukan seolah sebagai 'Benefit' bagi kalkulator Risiko.
    w1 = (bobot['c1'] / total_bobot) 
    w2 = (bobot['c2'] / total_bobot)  
    
    # Hitung Vektor S
    for row in data:
        row['vektor_s'] = (row['c1_total'] ** w1) * (row['c2_rawan'] ** w2)
        
    # Hitung Vektor V (Untuk Ranking)
    total_s = sum(row['vektor_s'] for row in data)
    for row in data:
        if total_s > 0:
            row['vektor_v'] = round(row['vektor_s'] / total_s, 5)
        else:
            row['vektor_v'] = 0
        
        # Klasifikasi Warna & Risiko berdasarkan sebaran nilai WP (N=35)
        if row['vektor_v'] > 0.050:
            row['risiko'] = 'Sangat Tinggi'
            row['warna'] = '#FFCDD2' # Light Pink
        elif row['vektor_v'] > 0.035:
            row['risiko'] = 'Tinggi'
            row['warna'] = '#FF5252' # Red
        elif row['vektor_v'] > 0.025:
            row['risiko'] = 'Sedang'
            row['warna'] = '#FFC107' # Orange/Yellow
        elif row['vektor_v'] > 0.015:
            row['risiko'] = 'Rendah'
            row['warna'] = '#8BC34A' # Light Green
        else:
            row['risiko'] = 'Aman'
            row['warna'] = '#4CAF50' # Green

    # Urutkan dari nilai tertinggi ke terendah untuk menentukan Ranking Risiko
    data_sorted = sorted(data, key=lambda x: x['vektor_v'], reverse=True)
    for i, row in enumerate(data_sorted):
        row['ranking_risiko'] = i + 1
        
    return data_sorted

@app.route('/')
def index():
    return redirect(url_for('dashboard'))

@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('index.html')

@app.route('/transaction')
@login_required
def transaction():
    return render_template('transaction.html')

@app.route('/checkout')
@login_required
def checkout():
    return render_template('checkout.html')

@app.route('/print')
@login_required
def print_report():
    data_mentah = load_data_jateng_spk()
    hasil_wp = hitung_wp(data_mentah)
    return render_template('print.html', data=hasil_wp)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')
        
        if not username or not password:
            flash('Username dan password harus diisi.', 'error')
            return render_template('register.html', hide_layout=True)
            
        if password != confirm_password:
            flash('Konfirmasi password tidak cocok.', 'error')
            return render_template('register.html', hide_layout=True)
            
        password_hash = generate_password_hash(password)
        
        conn = get_db_connection()
        try:
            conn.execute('INSERT INTO users (username, password) VALUES (?, ?)', (username, password_hash))
            conn.commit()
            flash('Registrasi berhasil! Silakan login.', 'success')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('Username sudah terdaftar. Gunakan username lain.', 'error')
        finally:
            conn.close()
            
    return render_template('register.html', hide_layout=True)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        
        if not username or not password:
            flash('Username dan password harus diisi.', 'error')
            return render_template('login.html', hide_layout=True)
            
        conn = get_db_connection()
        user = conn.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
        conn.close()
        
        if user and check_password_hash(user['password'], password):
            session['user_id'] = user['id']
            session['username'] = user['username']
            return redirect(url_for('dashboard'))
        else:
            flash('Username atau password salah.', 'error')
            
    return render_template('login.html', hide_layout=True)

@app.route('/logout')
def logout():
    session.pop('user_id', None)
    session.pop('username', None)
    flash('Anda telah berhasil logout.', 'info')
    return redirect(url_for('login'))

@app.route('/api/statistik_jateng')
@login_required
def api_statistik():
    data_mentah = load_data_jateng_spk()
    hasil_wp = hitung_wp(data_mentah)
    return jsonify(hasil_wp)

if __name__ == '__main__':
    app.run(debug=True)