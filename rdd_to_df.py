import file_path
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("rdd_to_df").getOrCreate()
#
# rdd = spark.sparkContext.parallelize([(1,"a"),(2,"b")])
# rdd.collect()
#
# print("rdd to dataframe")
# rdd_to_df = rdd.toDF(["id","name"])
# rdd_to_df.show()

print("dataframe to rdd")
df = spark.createDataFrame([(1,"h"),(2,"g")],["id","name"])

df_to_rdd = df.rdd
print(df_to_rdd.collect())
