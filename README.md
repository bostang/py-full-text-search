# Proyek `py-full-text-search`

Proyek ini adalah prototipe aplikasi *search engine* yang didesain untuk manajemen insiden dan *workaround* di lingkungan perusahaan. Aplikasi ini menggunakan pustaka **Whoosh** untuk melakukan *full-text search* terhadap data insiden, mempercepat proses `war-room` dan penemuan solusi.

## Tampilan Aplikasi

- Tampilan Depan

![1756285663256](image/README/1756285663256.png)

- Tampilan Laman Hasil Pencarian

![1756285703167](image/README/1756285703167.png)

- Tampilan Detail Insiden

![1756285819056](image/README/1756285819056.png)

## Fitur Utama

- **Pencarian Full-Text:** Cari insiden dan *workaround* dengan kata kunci spesifik.
- **Database Dokumen (Non-relasional):** Menyimpan data insiden dalam format JSON, cocok untuk data yang bervariasi dan tidak terstruktur.
- **Antarmuka Web Sederhana:** Antarmuka berbasis web untuk memudahkan pencarian.
- **Utilitas Konversi Data:** Alat untuk mengonversi data insiden dari format CSV ke JSON, dan memisahkan data menjadi file-file individual.

-----

## Instalasi

Untuk memulai proyek ini, pastikan Anda telah menginstal **Python 3.7+**. Kemudian, ikuti langkah-langkah di bawah ini:

1. **Clone repositori ini:**

    ```bash
    git clone https://github.com/bostang/py-full-text-search
    cd py-full-text-search
    ```

2. **Buat dan aktifkan *virtual environment*:**

    ```bash
    python -m venv venv
    # Di Windows
    venv\Scripts\activate
    # Di macOS/Linux
    source venv/bin/activate
    ```

3. **Instal semua dependensi:**

    ```bash
    pip install -r requirements.txt
    ```

-----

## Penggunaan

### Menjalankan Aplikasi Web

Sebelum menjalankan aplikasi, pastikan Anda telah mengonversi dan menempatkan data insiden Anda di direktori `incidents/`. Aplikasi akan secara otomatis melakukan pengindeksan saat pertama kali dijalankan.

Jalankan aplikasi dari direktori utama proyek:

```bash
python -m src.app
```

Aplikasi akan berjalan di `http://127.0.0.1:5000`.

### Menjalankan Utilitas

Direktori `src/util` berisi skrip-skrip untuk memproses data insiden.

#### 1\. Konversi CSV ke JSON

Gunakan skrip `csv_to_json.py` untuk mengonversi data insiden dari format CSV ke JSON.

```bash
python src/util/csv_to_json.py <input_csv_path> <output_json_path>
```

**Contoh:**

```bash
python src/util/csv_to_json.py incidents_agregated/bancslink.csv incidents_agregated/bancslink.json
```

#### 2\. Memisahkan JSON menjadi File Dokumen Individual

Setelah mengonversi data ke JSON, gunakan skrip `split_json_by_incident_id.py` untuk memisahkan file JSON besar menjadi file-file individual (satu file per insiden) di dalam direktori `incidents/`.

```bash
python src/util/split_json_by_incident_id.py <input_json_path> <output_directory>
```

**Contoh:**

```bash
python src/util/split_json_by_incident_id.py incidents_agregated/eLo-konsumer.json incidents/
```

Setelah menjalankan utilitas ini, direktori `incidents/` akan berisi semua file `.json` yang siap untuk diindeks oleh aplikasi.

<!-- # Top 10 Most Incidents Apps

- icons
- wondr
- B24
- BNIdirect
- NewCMS
- Avaloq
- Cardlink
- minicore
- FSCM
- ATM

```bash
python -m src.app
``` -->
