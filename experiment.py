import os
import time
import socket
import platform
from datetime import datetime
import numpy as np
import pandas as pd

# ==========================================
# 1. IDENTITAS SISTEM (WAJIB UNTUK SCREENSHOT)
# ==========================================
lingkungan = "DOCKER CONTAINER" if os.path.exists('/.dockerenv') else "HOST LAPTOP (LANGSUNG)"
print("=" * 45)
print(f"Lingkungan    : {lingkungan}")
print(f"Hostname      : {socket.gethostname()}")
print(f"Waktu Eksekusi: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print(f"OS / Platform : {platform.system()} {platform.release()}")
print("=" * 45)

# ==========================================
# 2. PARAMETER EKSPERIMEN (GANTI N SESUAI NIM)
# ==========================================
N = 151  # GANTI dengan 3 digit terakhir NIM ketua kelompok
JUMLAH_BARIS = N * 1000
FOLDER_BERSAMA = "data_bersama"
FILE_DATA = os.path.join(FOLDER_BERSAMA, f"dataset_N{N}.csv")

os.makedirs(FOLDER_BERSAMA, exist_ok=True)

# Membuat dataset CSV di folder bersama jika belum ada
if not os.path.exists(FILE_DATA):
    print(f"[INFO] Membuat dataset acak ({JUMLAH_BARIS:,} baris) di {FILE_DATA}...")
    np.random.seed(N)
    df_gen = pd.DataFrame({
        'id_transaksi': np.arange(1, JUMLAH_BARIS + 1),
        'kategori': np.random.choice(['A', 'B', 'C', 'D', 'E'], size=JUMLAH_BARIS),
        'nilai_1': np.random.randn(JUMLAH_BARIS) * 100,
        'nilai_2': np.random.randint(1, 5000, size=JUMLAH_BARIS)
    })
    df_gen.to_csv(FILE_DATA, index=False)

ukuran_mb = os.path.getsize(FILE_DATA) / (1024 * 1024)
print(f"File Dibaca   : {FILE_DATA} ({ukuran_mb:.2f} MB)")

# ==========================================
# 3. FUNGSI ANALISIS DATA (BACA + KOMPUTASI)
# ==========================================
def jalankan_analisis():
    # Mengukur pembacaan file dari folder bersama
    t0 = time.perf_counter()
    df = pd.read_csv(FILE_DATA)
    t1 = time.perf_counter()

    # Melakukan komputasi analisis data (grouping, agregasi, transformasi)
    df['skor_gabungan'] = np.sqrt(np.abs(df['nilai_1'])) * np.log1p(df['nilai_2'])
    ringkasan = df.groupby('kategori')[['nilai_1', 'nilai_2', 'skor_gabungan']].agg(['mean', 'std', 'sum'])
    t2 = time.perf_counter()

    waktu_baca = (t1 - t0) * 1000       # milidetik (ms)
    waktu_total = (t2 - t0) * 1000      # milidetik (ms)
    return waktu_baca, waktu_total

# ==========================================
# 4. PENGULANGAN 3 KALI & RATA-RATA
# ==========================================
hasil_runs = []
for i in range(1, 4):
    w_baca, w_total = jalankan_analisis()
    hasil_runs.append({
        'Run': f'Run {i}',
        'Waktu_Baca_CSV (ms)': round(w_baca, 2),
        'Waktu_Total_Eksekusi (ms)': round(w_total, 2)
    })

df_hasil = pd.DataFrame(hasil_runs)
rata_baca = df_hasil['Waktu_Baca_CSV (ms)'].mean()
rata_total = df_hasil['Waktu_Total_Eksekusi (ms)'].mean()

print("\n=== HASIL PENGUKURAN (3X PENGULANGAN) ===")
print(df_hasil.to_string(index=False))
print("-" * 45)
print(f"Rata-rata Waktu Baca File : {rata_baca:.2f} ms")
print(f"Rata-rata Waktu Total     : {rata_total:.2f} ms")
print("=" * 45)