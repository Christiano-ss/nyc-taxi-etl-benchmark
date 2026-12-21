# Pembangunan Batch ETL Pipeline Menggunakan PySpark dan Benchmarking Performa Format Penyimpanan (CSV vs. Parquet) pada Dataset NYC Taxi Trip (> 5 GB)

**Kategori Proyek:** Kategori A — *Batch ETL & Parquet Benchmark* (Data Engineering & Pipeline Benchmarking)

## 👥 Anggota Kelompok
| No | Nama | NIM | Peran |
|----|------|-----|-------|
| 1 | [CHRISTIANO SAMUEL SAPAN] | [241011063] | Lead Data Engineer & GitHub Maintainer (Ketua) |
| 2 | [ARYA AHMAD] | [241011087] | [Data Ingestion & Schema Engineer] |
| 3 | [ABRAR BASRI] | [241011048] | [ETL & Partitoning Engineer] |
| 3 | [MUHAMMAD ALIF AL FATHIR] | [241011075] | [Benchmarking & Visualization Analyst] |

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
