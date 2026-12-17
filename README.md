# nyc-taxi-etl-benchmark
Alur kerja dimulai dengan memuat file CSV NYC TLC (>5.000 MB) ke PySpark DataFrame, membersihkannya dengan filter, lalu meringkasnya menggunakan groupBy. Hasilnya disimpan dalam format Parquet berpartisi agar lebih efisien, dilanjutkan dengan perbandingan ukuran file dan waktu eksekusi kueri antara CSV dan Parquet.
