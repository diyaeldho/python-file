# import numpy as np

# Numpy- Employee Performance Analysis

# performance=np.array([75,80,85,90,95])
# print("Employees Performance scores:",performance)

# print("First score:",performance[0])
# print("Last score:",performance[-1])

# bomus=performance+5
# print("Scores after bomus:",bomus)

# print("Mean:",np.mean(performance))
# print("Median:",np.median(performance))
# print("Standard Deviations:",np.std(performance))
# print("Highest score:",np.max(performance))
# print("Lowest score:",np.min(performance))

# reshaped=performance.reshape(5,1)
# print("Reshape Array:",reshaped)

# bonus_array=np.array([2,3,4,5,6])
# final_score=performance+bonus_array
# print("Final Scores:",final_score)



# import pandas as pd

# salary=pd.Series(
#     [25000,30000,35000,40000,45000],
#     index=["Arun","Rahul","Anu","Sneha","John"]
# )
# print("Employee Salaries:",salary)

# print("Anu salary:",salary["Anu"])

# increased_salary=salary*1.10
# print("salary after 10% Increased:",increased_salary)

# print("Average salary:",salary.mean())
# print("Highest salary:",salary.max())

# print("Employess Earning above 30000:",salary[salary>30000])

# df=pd.read_csv('employees.csv')
# print(df)

# print(df.head())
# print(df.columns)
# print(df.info())

# print(df[['Name','Department','Salary']])
# print(df[df['Salary']>40000])
# print(df[df['Department']=='IT'])

# df['Annual_Salary']=df['Salary']*12
# df['Bonus']=df['Bonus'].fillna(0)
# df=df.drop(columns=['Age'])
# print(df)

# high_salary=df[df['Salary']>40000]
# print("Highest Earning Employees:",high_salary)

# department_data = {
#     'Department': ['HR', 'IT', 'Finance'],
#     'Department_Manager': ['Priya', 'Vijay', 'Kiran'],
#     'Location': ['Kochi', 'Bangalore', 'Chennai']
# }

# department_df = pd.DataFrame(department_data)
# print(department_df)

# final_report=pd.merge(
#     df,department_df,
#     on='Department',
#     how='inner'
# )
# print("Final Employee Report:",final_report)


