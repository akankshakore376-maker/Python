import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Akshu@123",
    database="student_db"
)

mycursor = mydb.cursor()

sql = "INSERT INTO students (id, name, age, city) VALUES (%s, %s, %s, %s)"

val = (5, "Rahul", 23, "Mumbai")

mycursor.execute(sql, val)
mydb.commit()

print("Student inserted successfully!")

mycursor.close()
mydb.close()