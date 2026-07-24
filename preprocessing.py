from pyspark.sql import SparkSession

# Membuat Spark Session
spark = SparkSession.builder \
    .appName("Housing Big Data") \
    .getOrCreate()

# Membaca dataset
df = spark.read.csv(
    "data/housing.csv",
    header=True,
    inferSchema=True
)

# Menampilkan 5 data pertama
print("=== 5 Data Pertama ===")
df.show(5)

# Menampilkan struktur data
print("=== Struktur Data ===")
df.printSchema()

# Menghitung jumlah data
print("Jumlah Data :", df.count())

# Menghapus data kosong
df = df.dropna()

# Menghapus data duplikat
df = df.dropDuplicates()

print("Jumlah Data Setelah Cleaning :", df.count())

print("Preprocessing selesai!")