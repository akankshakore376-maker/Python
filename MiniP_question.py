
class Student:
    def __init__(self, id, name, age, marks):
        self.id = id
        self.name = name
        self.age = age
        self.marks = marks

students = []
student_dict = {}

while True:
    print("\n1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Highest Marks")
    print("5. Average Marks")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        id = input("Enter ID: ")

        if id in student_dict:
            print("ID already exists")
            continue

        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        marks = float(input("Enter Marks: "))

        s = Student(id, name, age, marks)
        students.append(s)
        student_dict[id] = s
        print("Student Added")

    elif choice == "2":
        for s in students:
            print(s.id, s.name, s.age, s.marks)

    elif choice == "3":
        id = input("Enter ID: ")

        if id in student_dict:
            s = student_dict[id]
            print(s.id, s.name, s.age, s.marks)
        else:
            print("Student Not Found")

    elif choice == "4":
        if students:
            s = max(students, key=lambda x: x.marks)
            print("Highest Marks:", s.name, s.marks)
        else:
            print("No Students")

    elif choice == "5":
        if students:
            avg = sum(s.marks for s in students) / len(students)
            print("Average Marks:", avg)
        else:
            print("No Students!")

    elif choice == "6":
        print("Thank You")
        break

    else:
        print("Invalid Choice")

#2.
class Account:
    def __init__(self, acc_no, name, balance):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance
        self.history = []
accounts = {}

while True:
    print("\n1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. Transaction History")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        acc_no = input("Enter Account Number: ")

        if acc_no in accounts:
            print("Account already exists")
            continue

        name = input("Enter Name: ")
        balance = float(input("Enter Balance: "))

        a = Account(acc_no, name, balance)
        accounts[acc_no] = a
        print("Account Created")

    elif choice == "2":
        acc_no = input("Enter Account Number: ")

        if acc_no in accounts:
            amount = float(input("Enter Deposit Amount: "))
            a = accounts[acc_no]
            a.balance += amount
            a.history.append(("Deposit", amount))
            print("Deposit Successful")
        else:
            print("Account Not Found")

    elif choice == "3":
        acc_no = input("Enter Account Number: ")

        if acc_no in accounts:
            amount = float(input("Enter Withdraw Amount: "))
            a = accounts[acc_no]

            if amount > 0 and amount <= a.balance:
                a.balance -= amount
                a.history.append(("Withdraw", amount))
                print("Withdraw Successful!")
            else:
                print("Insufficient Balance or Invalid Amount")
        else:
            print("Account Not Found!")

    elif choice == "4":
        acc_no = input("Enter Account Number: ")

        if acc_no in accounts:
            print("Balance:", accounts[acc_no].balance)
        else:
            print("Account Not Found!")

    elif choice == "5":
        acc_no = input("Enter Account Number: ")

        if acc_no in accounts:
            for t in accounts[acc_no].history:
                print(t)
        else:
            print("Account Not Found")

    elif choice == "6":
        print("Thank You")
        break

    else:
        print("Invalid Choice")

#3.

class Book:
    def __init__(self, id, title, author):
        self.id = id
        self.title = title
        self.author = author
        self.issued = False

books = []
book_dict = {}
authors = set()

while True:
    print("\n1. Add Book")
    print("2. Display Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Search Book")
    print("6. Count Books")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        id = input("Enter ID: ")
        title = input("Enter Title: ")
        author = input("Enter Author: ")

        if id in book_dict:
            print("Book already exists")
        else:
            b = Book(id, title, author)
            books.append(b)
            book_dict[id] = b
            authors.add(author)
            print("Book Added!")

    elif choice == "2":
        for b in books:
            if b.issued == False:
                print(b.id, b.title, b.author)

    elif choice == "3":
        id = input("Enter Book ID: ")

        if id in book_dict:
            b = book_dict[id]
            if b.issued == False:
                b.issued = True
                print("Book Issued!")
            else:
                print("Already Issued!")
        else:
            print("Book Not Found!")

    elif choice == "4":
        id = input("Enter Book ID: ")

        if id in book_dict:
            b = book_dict[id]
            if b.issued == True:
                b.issued = False
                print("Book Returned!")
            else:
                print("Book is already available")
        else:
            print("Book Not Found")

    elif choice == "5":
        search = input("Enter Title or Author: ").lower()

        for b in books:
            if search in b.title.lower() or search in b.author.lower():
                print(b.id, b.title, b.author)

    elif choice == "6":
        available = 0
        issued = 0

        for b in books:
            if b.issued == True:
                issued += 1
            else:
                available += 1

        print("Available Books:", available)
        print("Issued Books:", issued)

    elif choice == "7":
        print("Thank You")
        break

    else:
        print("Invalid Choice")

#4.
class Employee:
    def __init__(self, id, name, department, salary):
        self.id = id
        self.name = name
        self.department = department
        self.salary = salary

employees = []
emp_dict = {}

while True:
    print("\n1. Add Employee")
    print("2. Search Employee")
    print("3. Display Department-wise")
    print("4. Highest Salary")
    print("5. Average Salary")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        id = input("Enter ID: ")

        if id in emp_dict:
            print("Employee already exists!")
            continue

        name = input("Enter Name: ")
        department = input("Enter Department: ")
        salary = float(input("Enter Salary: "))

        e = Employee(id, name, department, salary)
        employees.append(e)
        emp_dict[id] = e

        print("Employee Added!")

    elif choice == "2":
        id = input("Enter Employee ID: ")

        if id in emp_dict:
            e = emp_dict[id]
            print(e.id, e.name, e.department, e.salary)
        else:
            print("Employee Not Found")

    elif choice == "3":
        dept = input("Enter Department: ")

        for e in employees:
            if e.department.lower() == dept.lower():
                print(e.id, e.name, e.department, e.salary)

    elif choice == "4":
        if employees:
            e = max(employees, key=lambda x: x.salary)
            print("Highest Paid:", e.name, e.salary)
        else:
            print("No Employees")

    elif choice == "5":
        if employees:
            avg = sum(e.salary for e in employees) / len(employees)
            print("Average Salary:", avg)
        else:
            print("No Employees")

    elif choice == "6":
        print("Thank You")
        break

    else:
        print("Invalid Choice")

#5.
class Product:
    def __init__(self, id, name, price):
        self.id = id
        self.name = name
        self.price = price

class ShoppingCart:
    def __init__(self):
        self.cart = []
        self.products = {}

    def add_product(self):
        id = input("Enter ID: ")
        name = input("Enter Name: ")
        price = float(input("Enter Price: "))
        qty = int(input("Enter Quantity: "))

        p = Product(id, name, price)
        self.products[id] = p
        self.cart.append((id, qty))

        print("Product Added")

    def remove_product(self):
        id = input("Enter ID: ")

        for item in self.cart:
            if item[0] == id:
                self.cart.remove(item)
                print("Product Removed!")
                return
        print("Product Not Found")

    def update_quantity(self):
        id = input("Enter ID: ")
        qty = int(input("Enter New Quantity: "))

        for i in range(len(self.cart)):
            if self.cart[i][0] == id:
                self.cart[i] = (id, qty)
                print("Quantity Updated!")
                return
        print("Product Not Found!")

    def invoice(self):
        total = 0

        for id, qty in self.cart:
            p = self.products[id]
            print(p.name, p.price, qty)
            total += p.price * qty

        print("Total Bill:", total)

        if total > 5000:
            discount = total * 0.10
            total -= discount
            print("Discount:", discount)

        print("Final Bill:", total)
c = ShoppingCart()

while True:
    print("\n1. Add Product")
    print("2. Remove Product")
    print("3. Update Quantity")
    print("4. Generate Invoice")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        c.add_product()

    elif choice == "2":
        c.remove_product()

    elif choice == "3":
        c.update_quantity()

    elif choice == "4":
        c.invoice()

    elif choice == "5":
        print("Thank You")
        break
    else:
        print("Invalid Choice")

#6.
class Product:
    def __init__(self, id, name, price):
        self.id = id
        self.name = name
        self.price = price


class ShoppingCart:
    def __init__(self):
        self.cart = []
        self.products = {}

    def add_product(self):
        id = input("Enter ID: ")
        name = input("Enter Name: ")
        price = float(input("Enter Price: "))
        qty = int(input("Enter Quantity: "))

        p = Product(id, name, price)
        self.products[id] = p
        self.cart.append((id, qty))
        print("Product Added")

    def remove_product(self):
        id = input("Enter ID: ")

        for item in self.cart:
            if item[0] == id:
                self.cart.remove(item)
                print("Product Removed!")
                return
        print("Product Not Found!")

    def update_quantity(self):
        id = input("Enter ID: ")
        qty = int(input("Enter New Quantity: "))

        for i in range(len(self.cart)):
            if self.cart[i][0] == id:
                self.cart[i] = (id, qty)
                print("Quantity Updated!")
                return
        print("Product Not Found")

    def invoice(self):
        total = 0

        for id, qty in self.cart:
            p = self.products[id]
            print(p.name, p.price, qty)
            total += p.price * qty
        print("Total Bill:", total)

        if total > 5000:
            discount = total * 0.10
            total -= discount
            print("Discount:", discount)
        print("Final Bill:", total)
c = ShoppingCart()

while True:
    print("\n1. Add Product")
    print("2. Remove Product")
    print("3. Update Quantity")
    print("4. Generate Invoice")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        c.add_product()

    elif choice == "2":
        c.remove_product()

    elif choice == "3":
        c.update_quantity()

    elif choice == "4":
        c.invoice()

    elif choice == "5":
        print("Thank You")
        break
    else:
        print("Invalid Choice")

#7.
class Movie:
    def __init__(self, name, seats, price):
        self.name = name
        self.seats = seats
        self.price = price

movies = []
movie_dict = {}
movie_names = set()

while True:
    print("\n1. Add Movie")
    print("2. Display Available Seats")
    print("3. Book Tickets")
    print("4. Cancel Tickets")
    print("5. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Movie Name: ")
        seats = int(input("Available Seats: "))
        price = int(input("Ticket Price: "))

        m = Movie(name, seats, price)
        movies.append(m)
        movie_dict[name] = m
        movie_names.add(name)

        print("Movie Added!")

    elif choice == "2":
        for m in movies:
            print(m.name, "Available Seats:", m.seats)

    elif choice == "3":
        name = input("Enter Movie Name: ")
        if name in movie_dict:
            tickets = int(input("Number of Tickets: "))
            m = movie_dict[name]

            if tickets > 0 and tickets <= m.seats:
                m.seats -= tickets
                print("Total Price:", tickets * m.price)
                print("Tickets Booked!")
            else:
                print("Seats Not Available!")
        else:
            print("Movie Not Found!")

    elif choice == "4":
        name = input("Enter Movie Name: ")
        if name in movie_dict:
            tickets = int(input("Number of Tickets to Cancel: "))
            m = movie_dict[name]
            if tickets > 0:
                m.seats += tickets
                print("Tickets Cancelled")
            else:
                print("Invalid Number of Tickets")
        else:
            print("Movie Not Found")

    elif choice == "5":
        break
    else:
        print("Invalid Choice")

#8.
class Question:
    def __init__(self, question, options, correct_answer):
        self.question = question
        self.options = options
        self.correct_answer = correct_answer

    def display_question(self, number):
        print(f"\n{number}. {self.question}")

        for i, option in enumerate(self.options, 1):
            print(f"{i}. {option}")

class Student:
    def __init__(self, name):
        self.name = name
        self.score = 0

    def calculate_score(self, question, answer):
        if answer == question.correct_answer:
            self.score += 1
questions = [
    Question(
        "Which language is used for Android development?",
        ["Java", "HTML", "CSS", "SQL"], 1
    ),
    Question(
        "Which keyword is used to create an object in Python?",
        ["class", "new", "def", "object"], 1
    ),
    Question(
        "Which function is used to display output in Python?",
        ["input()", "print()", "display()", "show()"], 2
    ),
    Question(
        "Which of the following is a data type in Python?",
        ["loop", "int", "condition", "repeat"], 2
    ),
    Question(
        "Which symbol is used for comments in Python?",
        ["//", "/*", "#", "$"], 3
    )
]
name = input("Enter Student Name: ")
student = Student(name)
answers = []

print("\n===== ONLINE EXAMINATION =====")
for i, question in enumerate(questions, 1):

    question.display_question(i)

    while True:
        try:
            answer = int(input("Enter your answer (1-4): "))

            if 1 <= answer <= 4:
                break
            else:
                print("Invalid choice! Enter between 1 and 4.")

        except ValueError:
            print("Please enter a valid number.")

    answers.append(answer)
    student.calculate_score(question, answer)

print("\n===== EXAMINATION RESULT =====")
print("Student Name:", student.name)

for i, question in enumerate(questions):

    print(f"\nQuestion {i + 1}: {question.question}")

    print("Your Answer:",
          question.options[answers[i] - 1])

    print("Correct Answer:",
          question.options[question.correct_answer - 1])

    if answers[i] == question.correct_answer:
        print("Result: Correct")
    else:
        print("Result: Incorrect")

total = len(questions)
incorrect = total - student.score
percentage = (student.score / total) * 100

print("\n===== FINAL SCORE =====")
print("Total Questions:", total)
print("Correct Answers:", student.score)
print("Incorrect Answers:", incorrect)
print("Final Score:", student.score, "/", total)
print("Percentage:", percentage, "%")

if percentage >= 40:
    print("Status: PASS")
else:
    print("Status: FAIL")

print("\nThank you for attending the examination")

#9.
class Question:
    def __init__(self, question, options, answer):
        self.question = question
        self.options = options
        self.answer = answer

class Student:
    def __init__(self, name):
        self.name = name
        self.score = 0

questions = [
    Question("What is the capital of India?",
             ["Mumbai", "Delhi", "Pune", "Goa"], 2),

    Question("Which language is easy to learn?",
             ["Python", "HTML", "CSS", "SQL"], 1),

    Question("Which function displays output in Python?",
             ["input()", "print()", "read()", "show()"], 2)
]

name = input("Enter student name: ")
student = Student(name)

for q in questions:
    print("\n", q.question)

    for i, option in enumerate(q.options, 1):
        print(i, option)

    ans = int(input("Enter your answer (1-4): "))

    if ans == q.answer:
        print("Correct Answer!")
        student.score += 1
    else:
        print("Wrong Answer!")
        print("Correct answer:", q.options[q.answer - 1])

print("\n===== EXAM RESULT =====")
print("Student Name:", student.name)
print("Total Questions:", len(questions))
print("Correct Answers:", student.score)
print("Incorrect Answers:", len(questions) - student.score)
print("Final Score:", student.score, "/", len(questions))

percentage = (student.score / len(questions)) * 100
print("Percentage:", percentage, "%")

if percentage >= 40:
    print("Result: PASS")
else:
    print("Result: FAIL")

#10.
class Contact:
    def __init__(self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email
contacts = []
mobile_numbers = set()

while True:
    print("\n===== CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. Update Contact")
    print("3. Delete Contact")
    print("4. Search Contact")
    print("5. Display All Contacts")
    print("6. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter name: ")
        phone = input("Enter mobile number: ")

        if phone in mobile_numbers:
            print("Mobile number already exists!")
        else:
            email = input("Enter email: ")

            contact = Contact(name, phone, email)

            contacts.append({
                "name": contact.name,
                "phone": contact.phone,
                "email": contact.email
            })

            mobile_numbers.add(phone)
            print("Contact added successfully!")

    elif choice == "2":
        name = input("Enter name to update: ")

        for contact in contacts:
            if contact["name"].lower() == name.lower():
                contact["name"] = input("Enter new name: ")

                new_phone = input("Enter new mobile number: ")

                if new_phone == contact["phone"] or new_phone not in mobile_numbers:
                    mobile_numbers.remove(contact["phone"])
                    contact["phone"] = new_phone
                    mobile_numbers.add(new_phone)
                else:
                    print("Mobile number already exists!")

                contact["email"] = input("Enter new email: ")
                print("Contact updated successfully!")
                break
        else:
            print("Contact not found!")

    elif choice == "3":
        name = input("Enter name to delete: ")

        for contact in contacts:
            if contact["name"].lower() == name.lower():
                mobile_numbers.remove(contact["phone"])
                contacts.remove(contact)
                print("Contact deleted successfully!")
                break
        else:
            print("Contact not found!")

    elif choice == "4":
        name = input("Enter name to search: ")

        for contact in contacts:
            if contact["name"].lower() == name.lower():
                print("Name:", contact["name"])
                print("Mobile:", contact["phone"])
                print("Email:", contact["email"])
                break
        else:
            print("Contact not found!")

    elif choice == "5":
        if len(contacts) == 0:
            print("No contacts available!")
        else:
            print("\nAll Contacts:")
            for contact in contacts:
                print("Name:", contact["name"])
                print("Mobile:", contact["phone"])
                print("Email:", contact["email"])
                print("-------------------")

    elif choice == "6":
        print("Thank you for using Contact Book!")
        break

    else:
        print("Invalid choice! Try again.")
