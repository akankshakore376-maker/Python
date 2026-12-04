# 1.Animal Class
from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def eat(self):
        pass
class Dog(Animal):
    def eat(self):
        print("Dog eat bones")
class Cow(Animal):
    def eat(self):
        print("Cow eats grass")
d=Dog()
d.eat()
c=Cow()
c.eat()

# 2.Vehicle class
from abc import ABC, abstractmethod
class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass
    @abstractmethod
    def stop(self):
        pass
class Bike(Vehicle):
    def start(self):
        print("Bike starts with a kick or button")
    def stop(self):
        print("Bike stop using hand brakes")
class Car(Vehicle):
    def start(self):
        print("car starts with a key")
    def stop(self):
        print("Car stops using foot brakes")
b=Bike()
b.start()
b.stop()
c=Car()
c.start()
c.stop()

# 3 Bank class
from abc import ABC, abstractmethod
class Bank(ABC):
    @abstractmethod
    def calculate_interest(self, amount):
        pass
class SBI(Bank):
    def calculate_interest(self, amount):
        interest = amount * 0.05  
        print("SBI Interest:", interest)
class HDFC(Bank):
    def calculate_interest(self, amount):
        interest = amount * 0.07  
        print("HDFC Interest:", interest)
sbi = SBI()
sbi.calculate_interest(1000)
hdfc = HDFC()
hdfc.calculate_interest(1000)

# 4. Shape class
from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def calculate_area(self):
        pass
class Circle(Shape):
    def calculate_area(self):
        r = 5
        print("Circle Area:", 3.14 * r * r)
class Rectangle(Shape):
    def calculate_area(self):
        length, width = 4, 6
        print("Rectangle Area:", length * width)
class Triangle(Shape):
    def calculate_area(self):
        base, height = 4, 5
        print("Triangle Area:", 0.5 * base * height)
Circle().calculate_area()
Rectangle().calculate_area()
Triangle().calculate_area()

# 5.Employee class
from abc import ABC, abstractmethod
class Employee(ABC):
    @abstractmethod
    def calculate_salary(self):
        pass
class Manager(Employee):
    def calculate_salary(self):
        base = 50000
        bonus = 10000
        print("Manager Salary:", base + bonus)
class Developer(Employee):
    def calculate_salary(self):
        base = 40000
        bonus = 5000
        print("Developer Salary:", base + bonus)
Manager().calculate_salary()
Developer().calculate_salary()

# 6 .Payment class
from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def make_payment(self, amount):
        pass
class CardPayment(Payment):
    def make_payment(self, amount):
        print(f"Paid ₹{amount} using Credit/Debit Card.")
class UpiPayment(Payment):
    def make_payment(self, amount):
        print(f"Paid ₹{amount} using UPI.")
class CashPayment(Payment):
    def make_payment(self, amount):
        print(f"Paid ₹{amount} in Cash.")
CardPayment().make_payment(500)
UpiPayment().make_payment(250)
CashPayment().make_payment(100)

# 7 . Notification class
from abc import ABC, abstractmethod
class Notification(ABC):
    @abstractmethod
    def send_notification(self, message):
        pass
class EmailNotification(Notification):
    def send_notification(self, message):
        print("Sending Email:", message)
class SMSNotification(Notification):
    def send_notification(self, message):
        print("Sending SMS:", message)
EmailNotification().send_notification("Your order is confirmed!")
SMSNotification().send_notification("Your OTP is 4589.")

# 8 Foodorder class
from abc import ABC, abstractmethod
class FoodOrder(ABC):
    @abstractmethod
    def prepare_food(self):
        pass
class PizzaOrder(FoodOrder):
    def prepare_food(self):
        print("Preparing Pizza: Rolling dough, adding toppings, and baking.")
class BurgerOrder(FoodOrder):
    def prepare_food(self):
        print("Preparing Burger: Grilling patty and assembling bun.")
PizzaOrder().prepare_food()
BurgerOrder().prepare_food()

# 9 Transport class
from abc import ABC, abstractmethod
class Transport(ABC):
    @abstractmethod
    def calculate_fare(self, distance):
        pass
class Bus(Transport):
    def calculate_fare(self, distance):
        print("Bus Fare:", distance * 5)  # ₹5 per km
class Taxi(Transport):
    def calculate_fare(self, distance):
        print("Taxi Fare:", distance * 15)  # ₹15 per km
Bus().calculate_fare(10)
Taxi().calculate_fare(10)

# 10 Account class
from abc import ABC, abstractmethod
class Account(ABC):
    @abstractmethod
    def deposit(self, amount):
        pass
    @abstractmethod
    def withdraw(self, amount):
        pass
    @abstractmethod
    def check_balance(self):
        pass
class SavingsAccount(Account):
    def __init__(self, balance=0):
        self.balance = balance
    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited: {amount}")
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdrawn: {amount}")
        else:
            print("Insufficient balance!")
    def check_balance(self):
        print(f"Current Balance: {self.balance}")
acc = SavingsAccount(1000)
acc.deposit(500)
acc.withdraw(300)
acc.check_balance()







