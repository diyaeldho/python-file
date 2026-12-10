# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
# import seaborn as sns
# import requests
# from bs4 import BeautifulSoup

# df=pd.read_csv("sales1.csv")

# print(df.head())
# print(df.tail())
# print(df.info())
# print(df.describe())
# print(df.shape)
# print(df.isnull().sum())
# print(df.duplicated().sum())


# df['Order Date']=pd.to_datetime(df['Order Date'])

# sorted_sales=df.sort_values(by="Sales",ascending=False)
# print(sorted_sales.head(5))

# region_analysis=df.groupby("Region").agg(Total_Sales=("Sales","sum"),Average_Profit=("Profit","mean"))
# print(region_analysis)

# correlation=df["Sales"].corr(df["Profit"])
# print("Sales and Profit Correlation:",correlation)

# df["Month"] = df["Order Date"].dt.month

# monthly = df.groupby("Month")["Sales"].sum()

# plt.plot(monthly.index, monthly.values, marker="o")
# plt.title("Monthly Sales")
# plt.xlabel("Month")
# plt.ylabel("Sales")
# plt.show()

# region=df.groupby("Region")["Sales"].sum()
# plt.bar(region.index,region.values)
# plt.title("Region-wise Sales")
# plt.show()

# plt.scatter(df["Sales"],df["Profit"])
# plt.title("Sales vs Profit")
# plt.xlabel("Sales")
# plt.ylabel("Profit")
# plt.show()

# plt.hist(df["Profit"],bins=10)
# plt.title("Profit Distribution")
# plt.xlabel("Profit")
# plt.ylabel("Frequency")
# plt.show()

# plt.boxplot(df["Sales"])
# plt.title("Sales Distribution")
# plt.show()

# corr=df.select_dtypes(include="number").corr()
# sns.heatmap(corr,annot=True,cmap="coolwarm")
# plt.title("Correlation Heatmap")
# plt.show()

# url = "https://books.toscrape.com/"
# response = requests.get(url)
# print(response.status_code)
# soup=BeautifulSoup(response.text,"html.parser")

# product=soup.find_all("article",class_="product_pod")
# data=[]
# for p in product:
#     name=p.h3.a["title"]
#     price=p.find("p",class_="price_color").text
#     rating=p.find("p",class_="star-rating")["class"][1]
#     data.append([name,price,rating])
# product_df=pd.DataFrame(data,columns=["Name","Price","Rating"])
# print(product_df.head())

# product_df.to_csv("product.csv",index=False)

# from pyspark.sql import SparkSession
# from pyspark.sql.functions import sum, avg

# spark=SparkSession.builder.appName("Sales").getOrCreate()
# spark_df=spark.read.csv("sales1.csv",header=True,inferSchema=True)
# spark_df.printSchema()
# spark_df.show(5)

# spark_df.filter(spark_df.Sales>30000).show()

# spark_df.groupby("Region").agg(
#     sum("Sales").alias("Total Sales"),
#     avg("Profit").alias("Average Profit")
# ).show()
# spark.stop()

