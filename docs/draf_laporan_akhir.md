# Laporan Akhir Proyek: NYC Taxi ETL & Benchmark (PySpark)

## 1. Ringkasan Proyek
Proyek ini bertujuan untuk membangun *pipeline* ETL (*Extract, Transform, Load*) menggunakan **PySpark** guna memproses dataset NYC Taxi berskala besar (**6,89 GB** atau **47.248.845 baris**), melakukan optimasi penyimpanan dengan konversi ke format **Parquet terpartisi**, serta mengevaluasi performa antara format **CSV (Raw)** dan **Parquet (Partitioned)**.

---

## 2. Tim Pengembang

| No | Nama | NIM | Peran |
| :-: | :--- | :---: | :--- |
| 1 | **Christiano Samuel Sapan** | 241011063 | Lead Data Engineer & GitHub Maintainer (Ketua) |
| 2 | **Arya Ahmad** | 241011087 | Data Ingestion & Schema Engineer |
| 3 | **Abrar Basri** | 241011048 | ETL & Partitioning Engineer |
| 4 | **Muhammad Alif Al Fathir** | 241011075 | Benchmarking & Visualization Analyst |

---

## 3. Dataset dan Persiapan Data
* **Sumber Data:** 4 file CSV mentah NYC Taxi yang tersimpan di Google Drive (`raw/`).
* **Ukuran Total:** 7.050,38 MB (6,89 GB).
* **Jumlah Baris:** 47.248.845 baris.
* **Jumlah Kolom:** 19 kolom dengan tipe data terstandarisasi melalui `StructType` (`integer`, `timestamp`, `double`, `string`).
* **Temuan Kualitas Data Awal:** Hanya kolom `improvement_surcharge` yang memiliki **3 nilai NULL**; seluruh kolom lainnya bersih (`0` nilai NULL).

---

## 4. Metodologi dan Alur Pipeline

1. **Setup Environment (`notebooks/00_setup_env.ipynb`)**
   Menyiapkan *environment* PySpark di Google Colab dan menghubungkannya dengan direktori Google Drive tim.

2. **Data Ingestion & Schema (`notebooks/01_ingestion_schema.ipynb`)**
   * Menerapkan deteksi path dinamis (`os.path.exists`) agar notebook dapat dijalankan lintas akun Drive (`nyc_taxi/` atau `nyc_taxi (1)/`).
   * Mendefinisikan skema eksplisit (`StructType`) tanpa bergantung pada `inferSchema=True` untuk mencegah kesalahan pembacaan tipe data dan mempercepat proses inisialisasi.
   * Melakukan validasi awal jumlah file, ukuran data, total baris, serta pengecekan nilai kosong (*missing values*).

3. **ETL & Partitioning (`notebooks/02_etl_partitioning.ipynb`)**
   * Melakukan pembersihan dan transformasi data berdasarkan hasil validasi awal.
   * Menyimpan data hasil olahan ke dalam format **Parquet** di folder `processed_parquet/` dengan partisi berdasarkan tahun penjemputan (`pickup_year=2015` dan `pickup_year=2016`).

4. **Benchmarking & Visualization (`notebooks/03_benchmarking_viz.ipynb`)**
   * Membandingkan performa **CSV (Raw)** dan **Parquet (Partitioned)** berdasarkan tiga metrik utama: ukuran disk, waktu baca penuh (*Full Read Time*), dan waktu kueri agregasi (*Query Aggregation Time*).
   * Menyimpan ringkasan metrik ke `results/logs/benchmark_summary.csv` dan grafik perbandingan ke `results/figures/benchmark_comparison.png`.

---

## 5. Hasil Benchmark

| Metrik | CSV (Raw) | Parquet (Partitioned) | Peningkatan / Efisiensi |
| :--- | :---: | :---: | :---: |
| **Ukuran Disk (GB)** | 6,89 | 1,08 | **84,33%** (~6,38x lebih kecil) |
| **Full Read Time (detik)** | 120,98 | 45,18 | **62,65%** (~2,68x lebih cepat) |
| **Query Aggregation Time (detik)** | 176,01 | 25,79 | **85,35%** (~6,82x lebih cepat) |

![Grafik Perbandingan Benchmark CSV vs Parquet](../results/figures/benchmark_comparison.png)

### Analisis Singkat
* **Efisiensi Penyimpanan:** Format Parquet memangkas penggunaan ruang penyimpanan sebesar **5,81 GB (84,33%)** berkat kompresi dan struktur penyimpanan kolumnar.
* **Kecepatan Baca Penuh:** Waktu pembacaan seluruh dataset turun dari **120,98 detik** menjadi **45,18 detik** (**2,68x lebih cepat**).
* **Kecepatan Agregasi:** Kueri agregasi menunjukkan peningkatan terbesar dengan penurunan waktu dari **176,01 detik** menjadi **25,79 detik** (**6,82x lebih cepat**). Hal ini terjadi karena PySpark hanya membaca kolom yang diperlukan (*column pruning*) dan memanfaatkan partisi tahun.

---

## 6. Kesimpulan
Implementasi *pipeline* ETL PySpark dengan konversi format dari CSV mentah ke **Parquet terpartisi** terbukti sangat efektif untuk mengolah data berskala besar. Selain menghemat kapasitas penyimpanan lebih dari 84%, pendekatan ini mempercepat eksekusi kueri agregasi hampir 7 kali lipat dibandingkan membaca langsung dari file CSV mentah.
