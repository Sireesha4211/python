#1.  Create a BankAccount class that stores:
#• account number
# balance (should not be directly modifiable)
#You must:
#1. Make the balance attribute inaccessible from outside.
#2. Provide functions to deposit/withdraw that validate the amount.
#3. Prevent withdrawal if balance becomes negative.
#4. Show what happens if someone tries to modify balance directly and why
#encapsulation prevents it.

'''class BankAccount:
    def __init__(self,acno):
        self.acno=acno
        self.__bal=3000
    def deposit(self,amount):
        if amount > 0:
            self.__bal += amount
    def withdraw(self,amount):
        if self.__bal-amount>3000:
            self.__bal-=amount
            return self.__bal
        print("not enough bal")
    def show_balance(self):
        print("Balance:", self.__bal)
b1=BankAccount(19305055)
b2=BankAccount(19305056)
b1.deposit(100)
b1.withdraw(500)
b1.show_balance()

# 2. Design a Student class where marks:
# should always be between 0 and 100
# should never be set directly
# Enable updating marks only through a controlled method that performs range
# checks.
#Demonstrate:
# trying to assign marks manually
# why encapsulation protects invalid states

class student:
    def __init__(self,name):
        self.name=name
        self.__marks=0
    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
            print("Marks updated")
        else:
            print("Invalid marks")
    def get_marks(self):
        return self.__marks
s1 = student("Siri")
s1.set_marks(85)
print(s1.get_marks())
s1.set_marks(150)
s1.__marks = -20
print(s1.__marks)
from python.core.OOPS.Inheritance import employee


# 3. Create a SecureFile class that:
# stores content privately
# provides a method read(password)
# refuses access if the password is incorrect
# logs an "Unauthorized attempt" internally (cannot be accessed from outside)

class securefile:
    def __init__(self):
        self.__password = "1234"
        self.__data = "Important File"
    def read_file(self, password):
        if password == self.__password:
            print(self.__data)
        else:
            print("Access Denied")
f1 = securefile()
f1.read_file("1111")
f1.read_file("1234")

#4.Design an Employee class where:
# salary is hidden
# outsiders cannot read salary directly
# use getter method that logs each access attempt
# provide a method to update salary but only if the new salary is higher (prevent
#accidental downgrade)

class Employee:
    def __init__(self,name):
        self.name=name
        self.__sal=20000
    def get_sal(self):
        print(f"{self.name} is trying to access salary details")
        return self.__sal
    def set_sal(self,ns):
        if ns>self.__sal:
            self.__sal=ns
e1=Employee('E1')
e2=Employee('E2')
e1.get_sal()
e1.set_sal(40000)

# 5. Create a Product class where:
# price cannot be negative
# discount cannot exceed 70%
# internal final price calculation should not be directly exposed
# Provide only one public method get_final_price().

class Product:
    def __init__(self,price,discount):
        self.__price=price
        self.__discount=discount
        if price<0 or discount>70:
            print("Invalid Values")
    def get_final_price(self):
        return self.__price - (self.__price * self.__discount/100)
obj=Product(69,69)
print(obj.get_final_price())

#6. Create a Character class with:
# private _health
# methods to damage(points) and heal(points)
# health cannot drop below 0 or exceed max limit
# expose only current health through a read-only getter

class character:
    def __init__(self,max_health):
        self.__health=max_health
        self.__max=max_health
    def damage(self,points):
        self.__health=max(0, self.__health-points)
    def heal(self,points):
        self.__health=min(self.__max, self.__health+points)
    def get_health(self):
        return self.__health
obj=character(100)
obj.damage(3)
obj.heal(5)
print(obj.get_health())

# 7. Create:
# An Engine class with private state like temperature
# A Car class that uses an Engine but should:
# Not allow users to manipulate engine temperature
# Only expose methods like start_car() or cool_engine()

class engine:
    def __init__(self,temp):
        self.__temp=temp
    def start(self):
        if self.__temp>=10:
            print("start the car")
    def cool(self):
        if self.__temp>60:
            print("now need to cool the engine")
class car:
    def __init__(self, temp):
        self.engine = engine(temp)   # Car uses Engine
    def start_car(self):
        self.engine.start()
    def cool_engine(self):
        self.engine.cool()
obj=car(10)
obj.start_car()
obj.cool_engine()

# 8. Create a ShoppingCart class where:
# items are stored privately
# users cannot directly modify item list
# only add/remove methods are allowed
# provide a method to get a safe copy of the cart items (not direct reference to internal list)

class ShoppingCart:
    def __init__(self):
        self.__items = []
    def add_item(self, item):
        self.__items.append(item)
        print(f"{item} added to cart")
    def remove_item(self, item):
        if item in self.__items:
            self.__items.remove(item)
            print(f"{item} removed from cart")
        else:
            print(f"{item} not found in cart")
    def get_items(self):
        return self.__items.copy()
cart = ShoppingCart()
cart.add_item("Laptop")
cart.add_item("Mouse")
print(cart.get_items())
cart.remove_item("Mouse")
print(cart.get_items())

# 9. Implement a class incorrectly first:
# Attendance stored in a list
# Exposed directly so any outside code can modify it
#Then redesign properly:
# Make attendance private
# Provide controlled methods for marking attendance only

class incorrectly:
    def __init__(self,attendance:
        self.attendance=attendance'''
# 10. Create a class using @property and @setter for a private attribute.
# Then:
# 1. Show correct usage
# 2. Show how forgetting to use underscore prefix breaks encapsulation
# 3. Show what happens if you implement a setter without validation
