# NYC Taxi ETL & Benchmark (PySpark)

Proyek ini membangun *pipeline* ETL (*Extract, Transform, Load*) berbasis **PySpark** untuk mengolah dataset NYC Taxi berskala besar (**6,89 GB / 47.248.845 baris**), melakukan partisi data ke format **Parquet**, serta membandingkan performa penyimpanan dan kecepatan kueri antara **CSV (Raw)** dan **Parquet (Partitioned)**.

---

## 👥 Tim Pengembang

| No | Nama | NIM | Peran |
| :-: | :--- | :---: | :--- |
| 1 | **Christiano Samuel Sapan** | 241011063 | Lead Data Engineer & GitHub Maintainer (Ketua) |
| 2 | **Arya Ahmad** | 241011087 | Data Ingestion & Schema Engineer |
| 3 | **Abrar Basri** | 241011048 | ETL & Partitioning Engineer |
| 4 | **Muhammad Alif Al Fathir** | 241011075 | Benchmarking & Visualization Analyst |

---

## 📁 Struktur Repositori

```text
nyc-taxi-etl-benchmark/
├── data/                            # Referensi struktur data
├── docs/
│   └── draf_laporan_akhir.md        # Draf laporan akhir proyek
├── notebooks/
│   ├── 00_setup_env.ipynb           # Inisialisasi environment PySpark & Google Drive
│   ├── 01_ingestion_schema.ipynb    # Data ingestion, dynamic path, & explicit StructType schema
│   ├── 02_etl_partitioning.ipynb    # Pembersihan data & penyimpanan Parquet terpartisi
│   └── 03_benchmarking_viz.ipynb    # Pengujian performa CSV vs Parquet & visualisasi
├── results/
│   ├── figures/
│   │   └── benchmark_comparison.png # Grafik perbandingan performa
│   └── logs/
│       └── benchmark_summary.csv    # Ringkasan metrik benchmark
├── src/                             # Script pendukung (jika ada)
├── .gitignore
└── README.md
