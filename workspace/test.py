from pyspark.sql import SparkSession
import time

spark = SparkSession.builder \
    .appName("My First Distributed App") \
    .master("spark://spark-master:7077") \
    .getOrCreate()

print("========== 스파크 클러스터 연결 성공! ==========")

data = range(1, 1000001)
distData = spark.sparkContext.parallelize(data)

start_time = time.time()
result = distData.map(lambda x: x * 2).reduce(lambda a, b: a + b)
end_time = time.time()

print(f"========== 연산 결과: {result} ==========")
print(f"========== 걸린 시간: {end_time - start_time:.2f} 초 ==========")

spark.stop()