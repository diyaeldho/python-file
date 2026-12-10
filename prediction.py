# from sklearn.linear_model import LinearRegression
# import numpy as np

# # # Step 1: Create input data
# # x=np.array([[1],[2],[3],[4]])

# # # Step 2: Create output data
# # y=np.array([[100],[200],[300],[400]])

# # # Step 3: Create the model
# # model=LinearRegression()

# # # Step 4: Train the model
# # model.fit(x,y)

# # # Step 5: Predict sales for 5 Months
# # prediction=model.predict([[5]])

# # # Step 6: Display the result
# # print("Prediction sales:",prediction)



# import pandas as pd
# import matplotlib.pyplot as plt
# from sklearn. model_selection import train_test_split
# from sklearn.metrics import mean_absolute_error,r2_score

# data={
#     "Month":[1,2,3,4,5,6,7,8,9,10],
#     "Sales":[20000,25000,30000,35000,40000,450000,50000,55000,60000,65000
#   ]
# }
# df=pd.DataFrame(data)
# print("Original Dataset")
# print(df)


# x=df[["Month"]]
# y=df[["Sales"]]

# x_train,x_test,y_train,y_test=train_test_split(
#     x,
#     y,
#     test_size=0.2,
#     random_state=42
# )


# model=LinearRegression()

# model.fit(x_train,y_train)

# prediction=model.predict(x_test)
# print("Actual sales:",y_test.values)
# print("Prediction Sales:",prediction)

# mae=mean_absolute_error(y_test,prediction)
# r2=r2_score(y_test,prediction)
# print("Model Evalutaion:",)
# print("MAE:",mae)
# print("R2 score:",r2)


# future_prediction=model.predict([[11]])
# print("Prediction Sales for Month 11.")
# print(future_prediction)

# plt.scatter(x,y,label="Actual sales")
# plt.plot(x,model.predict(x),label="Regression line")
# plt.xlabel("Month")
# plt.ylabel("Sales")
# plt.title("Sales Prediction Usine Linera regression")
# plt.legend()
# plt.show()



# import pandas as pd
# import matplotlib.pyplot as plt
# from sklearn.cluster import KMeans

# data={
#     "Income":[20,30,25,80,90,85],
#     "Spending":[5,10,8,60,70,65]
# }
# df=pd.DataFrame(data)
# print(df)

# KMeans=KMeans(n_clusters=2,random_state=42,n_init=10)
# df['Cluster']=KMeans.fit_predict(df)
# print(df)

# plt.scatter(df['Income'],df['Spending'],c=df['Cluster'])
# plt.xlabel('Income')
# plt.ylabel('Spending')
# plt.title('Customer Segmentation using K-Means')
# plt.show()

# inertia_value=[]
# for k in range(1,6):
#   model=KMeans(
#     n_clusters=k,
#     random_state=42,
#     n_init=10)

#   model.fit(df[['Income','Spending']])
#   inertia_value.append(model.inertia_)

# plt.plot(range(1,6),inertia_value,marker='o')
# plt.xlabel("number of Clusters(K)")
# plt.ylabel("Inertia")
# plt.title("Elbow Method")
# plt.show()


