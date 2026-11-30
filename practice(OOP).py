class Cafe():
    def __init__(self,D_name,size):
        self.D_name = D_name
        self.size = size 

    def describe(self):
        print("name:", self.D_name)
        print("Size :", self.size)

c = Cafe("Coffe","Samll")
c.describe()

#2
class Book():
    def __init__(self,title,author,is_checked_out = False):
        self.title = title
        self.author = author

    def checkout(self):
        self.is_checked_out = True
        print("Book Checked out")

    def return_book(self):
        self.is_checked_out = False
        print("Book is returned")

b = Book("python","Guido van Rossum")
b.checkout()
b.return_book()

#3.
class PetFeeder:
    def __init__(self, pet_name):
        self.pet_name = pet_name
        self.meals_fed = 0

    def feed(self):
        self.meals_fed += 1
        return self.meals_fed
    
p = PetFeeder("Tommy")
print(p.feed())
print(p.feed())

#4.
class Thermostat:
    def __init__(self, room_name, temperature):
        self.room_name = room_name
        self.temperature = temperature

    def raise_temp(self, amount):
        self.temperature += amount
        print("Temperature:", self.temperature)

    def lower_temp(self, amount):
        self.temperature -= amount
        print("Temperature:", self.temperature)

t = Thermostat("Bedroom", 20)
t.raise_temp(3)
t.lower_temp(2)

#5
class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, name):
        self.items.append(name)

    def item_count(self):
        return len(self.items)

cart = ShoppingCart()
cart.add_item("Milk")
cart.add_item("Bread")
print(cart.item_count())