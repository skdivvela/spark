# spark
from pyspark import rdd
from pyspark.sql import SparkSession
from pyspark.sql.functions import *
sp=SparkSession.builder.appName("Santosh Test").getOrCreate()
customers=sp.read.csv("/content/drive/MyDrive/Spark/customers_large.csv",header=True,inferSchema=True)
orders=sp.read.csv("/content/drive/MyDrive/Spark/orders_large.csv",header=True,inferSchema=True)
customers_filtered=customers.filter(col("age")>30)
inner_join=customers_filtered.join(orders,"customer_id","inner")
inner_join.write.mode("overwrite").parquet("output/total_file")
inner_join.createOrReplaceTempView("Joined_Table")

results_df=sp.sql("select * from Joined_table")
results_df.show()
