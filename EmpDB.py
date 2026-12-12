
import mysql.connector
class EmployeeDb_info:

    def __init__(self):
        self.con = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Akshu@123",
            database="batch1342"
        )
    # def insertData(self):
    #     cur = self.con.cursor()
    #     cur.execute(
    #         "INSERT INTO employee(empid,name,salary,dept) VALUES(%s,%s,%s,%s)",
    #         (129, 'Nitin', '5LPA', 'python')
    #     )
    #     self.con.commit()
    #     print("Inserted successfully!")
    #     cur.close()

    # def deleteData(self):
    #     cur = self.con.cursor()
    #     cur.execute(
    #         "DELETE FROM employee WHERE empid = %s",
    #         (125,)
    #     )
    #     self.con.commit()
    #     print("Deleted successfully!")
    #     cur.close()

    # def updateData(self):
    #     cur = self.con.cursor()
    #     cur.execute(
    #         "UPDATE employee SET salary=%s, dept=%s WHERE empid=%s",
    #         ('14LPA', 'Gen AI', 126)
    #     )
    #     self.con.commit()
    #     print("Updated successfully!")
    #     cur.close()

    # def getAllData(self):
    #     cur = self.con.cursor()
    #     cur.execute("SELECT * FROM employee")
    #     records = cur.fetchall()

    #     for r in records:
    #         print(r)
    #     cur.close()

    def getSingleData(self):
        cur = self.con.cursor()
        cur.execute(
            "SELECT * FROM employee WHERE empid=%s",
            (126,)
        )
        data = cur.fetchone()
        print(data)
        cur.close()

    # def closeConnection(self):
    #     self.con.close()

emp = EmployeeDb_info()
# emp.insertData()
# emp.getAllData()
emp.getSingleData()
# emp.updateData()
# emp.deleteData()
# emp.closeConnection()
