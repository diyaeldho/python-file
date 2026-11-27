# from pyspark.sql import SparkSession

# #Step 1: create Spark session
# jar_path = "C:/Users/HP/Downloads/mysql-connector-j-26.10.0/mysql-connector-j-26.10.0.jar"

# spark = SparkSession.builder \
#     .appName("MySQLIntegration") \
#     .config("spark.driver.extraClassPath", jar_path) \
#     .config("spark.executor.extraClassPath", jar_path) \
#     .getOrCreate()

# # Step 2: Set Spark log Level

# spark.sparkContext.setLogLevel("WARN")

# # Step 3: Read data from MySQL

# df_mysql=spark.read.format("jdbc")\
#   .option(
#       "url",
#       "jdbc:mysql://localhost:3306/Company_db?useSSL=false&allowPublicKeyRetrieval=true& serverTimezone=UTC"

#   )\
#  .option("dbtable","employees")\
#  .option("user","root")\
#  .option("password","Dhiyaeldho@20")\
#  .option("driver","com.mysql.cj.jdbc.Driver")\
#  .load()

# # Step 4: Dispaly Mysql Data

# print("Employees data from MySQL:")
# df_mysql.show()

# # Step 5: Display Schema

# print("Table Schema:")
# df_mysql.printSchema()

# # Step 6: Count Employees

# print("Total Employees:",df_mysql.count())

# # Step 7: Filter IT department

# print("IT Department Employees:")
# df_mysql.filter(df_mysql.Department=="IT").show()

# # Step 8: Calculate Average salary

# from pyspark.sql.functions import avg
# print("Average salary:")
# df_mysql.select(avg("Salary").alias("Average_Salary")).show()

# # Step 9: Stop Spark Session

# spark.stop()



