# Pembangunan Batch ETL Pipeline Menggunakan PySpark dan Benchmarking Performa Format Penyimpanan (CSV vs. Parquet) pada Dataset NYC Taxi Trip (> 5 GB)

**Kategori Proyek:** Kategori A — *Batch ETL & Parquet Benchmark* (Data Engineering & Pipeline Benchmarking)

## 👥 Anggota Kelompok
| No | Nama | NIM | Peran |
|----|------|-----|-------|
| 1 | [Nama Anda] | [NIM Anda] | Lead Data Engineer & GitHub Maintainer (Ketua) |
| 2 | [Nama Anggota 2] | [NIM] | [Peran Anggota 2] |
| 3 | [Nama Anggota 3] | [NIM] | [Peran Anggota 3] |
| 3 | [Nama Anggota 4] | [NIM] | [Peran Anggota 4] |

## 📌 Deskripsi Proyek
Proyek ini bertujuan membangun alur *Batch ETL (Extract, Transform, Load)* berbasis **Apache PySpark** untuk mengolah dataset **NYC Taxi Trip** berukuran lebih dari 5 GB, serta melakukan *benchmarking* performa antara format penyimpanan **CSV** (row-based) dan **Parquet** (columnar, kompresi Snappy).

### Metrik Benchmarking
1. **Waktu Eksekusi (Execution Time):** *Write time*, *full read time*, serta *query aggregation time*.
2. **Efisiensi Penyimpanan (Storage Efficiency):** Ukuran total file output di disk serta rasio kompresi (CSV vs. Parquet).

## ⚙️ Cara Menjalankan Proyek
1. Clone repositori:
   ```bash
   git clone [https://github.com/Christiano-ss/nyc-taxi-etl-benchmark.git](https://github.com/Christiano-ss/nyc-taxi-etl-benchmark.git)
   cd nyc-taxi-etl-benchmark
