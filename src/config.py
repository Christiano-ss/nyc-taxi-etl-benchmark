from pyspark.sql import SparkSession

def get_spark_session(app_name: str = "NYC-Taxi-ETL-Benchmark", driver_memory: str = "8g") -> SparkSession:
    """Membuat dan mengembalikan SparkSession terstandar untuk seluruh anggota tim."""
    return (
        SparkSession.builder
        .appName(app_name)
        .config("spark.driver.memory", driver_memory)
        .config("spark.sql.shuffle.partitions", "200")
        .config("spark.sql.parquet.compression.codec", "snappy")
        .getOrCreate()
    )

# Konfigurasi Path (sesuaikan dengan lokasi Google Drive bersama tim Anda)
RAW_DATA_PATH = "/content/drive/MyDrive/nyc_taxi/raw/"
OUTPUT_CSV_PATH = "/content/drive/MyDrive/nyc_taxi/processed_csv/"
OUTPUT_PARQUET_PATH = "/content/drive/MyDrive/nyc_taxi/processed_parquet/"
BENCHMARK_LOG_PATH = "results/logs/benchmark_results.csv"
