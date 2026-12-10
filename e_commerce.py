# import numpy as np
# import pandas as pd

# import mysql.connector
# conn=mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="Dhiyaeldho@20",
#     database="ecommerce_db"
# )
# # if conn.is_connected():
# #      print("MySQL connection successful!") 
# cursor=conn.cursor()
# cursor.execute("select * from ecommerce_sales")
# records=cursor.fetchall()
# for row in records:
#     print(row)
# cursor.close()
# conn.close()

# columns = [col[0] for col in cursor.description]

# # Create DataFrame with column names
# df = pd.DataFrame(records, columns=columns)

# print(df)

# print(df.head())
# print(df.info())
# print(df.describe())
# print(df.isnull().sum())
# print(df.corr(numeric_only=True))

# import matplotlib.pyplot as plt
# import seaborn as sns

# sns.barplot(data=df,x="City",y="Items Purchased")
# plt.title("Items Purchased by city")
# plt.show()

# sns.boxplot(data=df,x="Gender",y="Total Spend")
# plt.title("Total spend by gender")
# plt.show()




