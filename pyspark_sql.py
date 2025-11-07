import file_path
from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder.appName("pyspark sql").getOrCreate()

df = spark.createDataFrame([(1,"arun"),(2,"tarun")],["id","name"])
df.cache()
df.createTempView("employee")

spark.sql("SELECT * FROM employee").show()
spark.sql("select id from employee")
