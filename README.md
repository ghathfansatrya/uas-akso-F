# Proyek UAS Arsitektur Komputer dan Sistem Operasi (AKSO)
## Studi Kasus F: Analisis Data di dalam Container Docker

### Identitas Kelompok 5
* **Ketua Kelompok**: Kaila Zalfa Ashofa - 26031554151
* **Anggota 1**: Octavia Anggraini - 26031554013
* **Anggota 2**: Ghathfan Satrya Harani - 26031554135 
* **Parameter `N` (3 digit terakhir NIM ketua)**: [N:151]`

---

### Struktur Berkas Proyek
* `experiment.py` : Skrip utama Python untuk pembuatan dataset sintetik dan pengukuran waktu baca CSV (I/O) serta komputasi.
* `Dockerfile` : Konfigurasi untuk membangun Docker image berbasis `python:3.14-slim`.
* `requirements.txt` : Daftar pustaka Python beserta versi lengkapnya (`numpy` dan `pandas`).
* `UAS_Kelompok_5_StudiKasus_F.ipynb` : Notebook Jupyter berisi seluruh hasil eksekusi dan visualisasi grafik.
* `README.md` : Panduan cara menjalankan ulang proyek eksperimen.

---

### Cara Menjalankan Eksperimen

#### 1. Eksekusi Langsung pada Sistem Operasi Host (Lokal)
Pastikan Python 3 dan dependensi sudah terinstal, lalu jalankan:
```bash
pip install -r requirements.txt
python experiment.py

#### 2. Eksekusi di Dalam Container (Lokal)
#Build docker image :
docker build -t uas-akso-f:slim .
#Cek ukuran image
docker images uas-akso-f:slim
#Jalankan Container (dengan Folder Bersama / Bind Mount):\
docker run --rm -v "${PWD}\data_bersama:/app/data_bersama" uas-akso-f:slim
#Jalankan Container dengan Pembatasan Resource (Eksplorasi CPU & RAM):
docker run --rm --cpus="1.0" --memory="512m" -v "${PWD}\data_bersama:/app/data_bersama" uas-akso-f:slim
