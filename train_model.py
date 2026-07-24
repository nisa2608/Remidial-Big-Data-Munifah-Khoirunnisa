from pyspark.sql import SparkSession
from pyspark.ml.feature import StringIndexer, VectorAssembler
from pyspark.ml.regression import LinearRegression
from pyspark.ml import Pipeline

# Membuat Spark Session
spark = SparkSession.builder \
    .appName("Housing ML") \
    .getOrCreate()

# Membaca dataset
df = spark.read.csv(
    "data/housing.csv",
    header=True,
    inferSchema=True
)

# Menghapus data kosong
df = df.dropna()

# Kolom kategori yang harus diubah menjadi angka
categorical_cols = [
    "mainroad",
    "guestroom",
    "basement",
    "hotwaterheating",
    "airconditioning",
    "prefarea",
    "furnishingstatus"
]

# Membuat StringIndexer
indexers = [
    StringIndexer(inputCol=col, outputCol=col + "_index")
    for col in categorical_cols
]

# Semua fitur yang digunakan
feature_cols = [
    "area",
    "bedrooms",
    "bathrooms",
    "stories",
    "parking"
] + [col + "_index" for col in categorical_cols]

assembler = VectorAssembler(
    inputCols=feature_cols,
    outputCol="features"
)

lr = LinearRegression(
    featuresCol="features",
    labelCol="price"
)

pipeline = Pipeline(stages=indexers + [assembler, lr])

# Membagi data
train, test = df.randomSplit([0.8, 0.2], seed=42)

# Training
model = pipeline.fit(train)

# Prediksi
predictions = model.transform(test)

print("=== Hasil Prediksi ===")
predictions.select("price", "prediction").show(10)

# Evaluasi
from pyspark.ml.evaluation import RegressionEvaluator

evaluator = RegressionEvaluator(
    labelCol="price",
    predictionCol="prediction",
    metricName="rmse"
)

rmse = evaluator.evaluate(predictions)

print("RMSE :", rmse)

# Menyimpan model
model.write().overwrite().save("model/housing_model")

print("Model berhasil disimpan.")