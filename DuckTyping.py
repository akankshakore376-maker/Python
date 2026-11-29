#1.
class Dog:
    def sound(self):
        print("Dog barks")

class Cat:
    def sound(self):
        print("Cat meows")

def make_sound(animal):
    animal.sound()
d = Dog()
c = Cat()
make_sound(d)
make_sound(c)

#2.
class Car:
    def start(self):
        print("Car started")

class Bike:
    def start(self):
        print("Bike started")

def start_vehicle(vehicle):
    vehicle.start()
start_vehicle(Car())
start_vehicle(Bike())

#3.
class Laptop:
    def power_on(self):
        print("Laptop is ON")

class Mobile:
    def power_on(self):
        print("Mobile is ON")

def turn_on(device):
    device.power_on()
turn_on(Laptop())
turn_on(Mobile())

#4.
class CreditCard:
    def pay(self, amount):
        print(f"Paid {amount} using Credit Card")

class UPI:
    def pay(self, amount):
        print(f"Paid {amount} using UPI")

class Cash:
    def pay(self, amount):
        print(f"Paid {amount} using Cash")

def make_payment(payment_method, amount):
    payment_method.pay(amount)
make_payment(CreditCard(), 500)
make_payment(UPI(), 1000)
make_payment(Cash(), 200)

#5.
class Developer:
    def work(self):
        print("Developer writes code")

class Tester:
    def work(self):
        print("Tester tests software")

class Manager:
    def work(self):
        print("Manager manages the team")

def perform_work(employee):
    employee.work()
perform_work(Developer())
perform_work(Tester())
perform_work(Manager())

#6.
class Email:
    def send(self):
        print("Sending Email")

class SMS:
    def send(self):
        print("Sending SMS")

class WhatsApp:
    def send(self):
        print("Sending WhatsApp message")

def send_notification(notification):
    notification.send()
send_notification(Email())
send_notification(SMS())
send_notification(WhatsApp())

#7
class Dog:
    def sound(self):
        print("Bark")

class Cat:
    def sound(self):
        print("Meow")

def animal(obj):
    obj.sound()
animal(Dog())
animal(Cat())

#8.
class Teacher:
    def work(self):
        print("Teaching")

class Student:
    def work(self):
        print("Studying")

def do_work(obj):
    obj.work()
do_work(Teacher())
do_work(Student())

#9.
class Mobile:
    def on(self):
        print("Mobile ON")
class Laptop:
    def on(self):
        print("Laptop ON")
def power(obj):
    obj.on()
power(Mobile())
power(Laptop())

#10.
class Apple:
    def eat(self):
        print("Eating Apple")

class Banana:
    def eat(self):
        print("Eating Banana")

def food(obj):
    obj.eat()
food(Apple())
food(Banana())