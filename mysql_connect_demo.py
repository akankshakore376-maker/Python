print("NEW FILE RUNNING")
import mysql.connector
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Akshu@123",
    database="student_db"
)

print("Database connected successfully!")
mydb.close()