import mysql.connector


# ----- Connect Python to Mysql ----- 
# Establish connection

# conn=mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="Dhiyaeldho@20",
#     database="Company_db"
# )

# # check connection
# if conn.is_connected():
#     print("MySQL connection successfull")

# # close connection
# conn.close()

# ----- Fetch Data from Mysql to using Python -----

# connect to Myswl

# conn=mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="Dhiyaeldho@20",
#     database="Company_db"
# )

# # craete cursor

# cursor=conn.cursor()

# # Exceute SQL Query

# cursor.execute("SELECT * FROM employees")

# # Fetch All Records

# records=cursor.fetchall()

# # Dispay records
# for row in records:
#     print(row)

# # close cursor and connection
# cursor.close()
# conn.close()

# ----- Fetch Specific Records Using WHERE -----

# conn=mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="Dhiyaeldho@20",
#     database="Company_db"
# )

# cursor=conn.cursor()
# query="SELECT * FROM employees WHERE Department ='IT'"
# cursor.execute(query)
# records=cursor.fetchall()
# for row in records:
#     print(row)
# cursor.close()
# conn.close()

# ----- Insert records Using Python -----

# conn=mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="Dhiyaeldho@20",
#     database="Company_db"
# )
# cursor=conn.cursor()
# query="""
# INSERT INTO employees
# (EmpID,Name,Department,Salary,Experience)
# VALUES(%s,%s,%s,%s,%s)
# """
# values=(11,'John','IT',48000,3)

# cursor.execute(query,values)

# conn.commit()
# print("Record instead successfully")
# cursor.close()
# conn.close()

# -----  Update Records Using Python -----

# conn=mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="Dhiyaeldho@20",
#     database="Company_db"
# )
# cursor=conn.cursor()

# query="""
# UPDATE employees
# SET Salary=%s
# WHERE EmpID=%s
# """
# values=(50000,1)

# cursor.execute(query,values)

# conn.commit()
# print("Record instead successfully")
# cursor.close()
# conn.close()

# ----- Delete Records Using Python -----

# conn=mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="Dhiyaeldho@20",
#     database="Company_db"
# )
# cursor=conn.cursor()

# query="DELETE FROM employees WHERE EmpID=%s"
# values=(11,)
# cursor.execute(query,values)

# conn.commit()
# print("Record Deletesd sucessfuly")
# cursor.close()
# conn.close()

# ----- Fetch One Record Using fetchone() -----

# conn=mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="Dhiyaeldho@20",
#     database="Company_db"
# )
# cursor=conn.cursor()
# cursor.execute("SELECT * FROM employees")
# record=cursor.fetchone()
# print(record)
# # cursor.close()
# conn.close()

# ----- Error Handling Using try-except -----

# try:
#     conn=mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="Dhiyaeldho@20",
#     database="Company_db"
# )

#     if conn.is_connected():
#         print("MySQL connection successfull")
# except mysql.connector.Error as e:
#   print("Error:",e)
# finally:
#    if 'conn' in locals()and conn.is_connected():
#       conn.close()
#       print("Connection closed")



