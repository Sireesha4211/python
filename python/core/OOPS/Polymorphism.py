# Q1. Create a class Animal with make_sound() and derived classes Dog, Cat, Cow that
# override it. Demonstrate polymorphism by iterating over a list of different animal objects and calling
# make_sound().
from signal import valid_signals


class Animal:
    def make_sound(self):
        print("Making sound")
class Dog(Animal):
    def make_sound(self):
        print("dogs are barking")
class Cat(Animal):
    def make_sound(self):
        print("cats are running")
class Cow(Animal):
    def make_sound(self):
        print("cows are standing")
def animal_sound(animal):
    animal.make_sound()
d=Dog()
c=Cat()
cw=Cow()
animal_sound(d)
animal_sound(c)
animal_sound(cw)
        #vs
animals=[Dog(),Cat(),Cow()]
for animal in animals:
    animal.make_sound()
        #vs
d=Dog()
c=Cat()
cw=Cow()
d.make_sound()
c.make_sound()
cw.make_sound()

# Q2. Write a function operate(device) that calls device.start().
#Pass in objects of Car, Computer, and WashingMachine — all of which define a start()
#method, but share no inheritance relationship.
#Show that Python’s polymorphism works through behavior, not type.

class car:
    def start(self):
        print("car starts using key")
class computer:
    def start(self):
        print("computer works using monitor")
class washingMachine:
    def start(self):
        print("washing machine starts washing")
def operate(device):
    device.start()
c=car()
com=computer()
wm=washingMachine()
operate(c)
operate(com)
operate(wm)

# Q3. Create a Vector class that supports:
# + operator → add coordinates
# == operator → compare equality
# Show how operator overloading gives natural polymorphism to user-defined classes.

class vector:
    def __init__(self,x,y):
        self.x=x
        self.y=y

    def __add__(self,other):
        return vector(self.x+other.x,self.y+other.y)
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y
    def __repr__(self):
        return f"({self.x},{self.y})"
v1=vector(1,2)
v2=vector(2,3)
v3=vector(3,4)
print(v1+v2+v3)

# Q4. Create a base class Transport with move() and derived classes Bus and Bike that
# override it but also call the parent implementation using super().
# Show the combination of reuse + custom behavior.

class Transport:
    def move(self):
        print("Transport moves")
class Bus(Transport):
    def move(self):
        super().move()
        print("Bus moves")
class Bike(Transport):
    def move(self):
        super().move()
        print("Bike moves")
obj=Bike()
obj.move()
obj=Bus()
obj.move()

# Q6. Design:
# Base class Payment with process(amount)
# Subclass CreditCardPayment adds process(amount, card_type)
#Demonstrate what happens when overriding with different signatures and how Python handles it.

class payment:
    def process(self,amount):
        print(f"processing amount {amount}")
class creditcardpayment(payment):
    def process(self,amount,card_type="union"):
        print(f"processing amount {amount} and type {card_type}")
p=payment(10000)
cc=creditcardpayment()
p.process(100000)
cc.process(200000,"ATM")
cc.process(30000)


# Q7. Create:
# Class Sorter with change(strategy) method. Separate strategy classes: BS, MS, QS,
# each implementing a different logic method.
# Demonstrate how polymorphism can be achieved without inheritance by using
# interchangeable strategy objects.

class Sorter:
    def strategy(self):
        pass
class BS:
    def strategy(self):
        print("bubble sort")
class MS:
    def strategy(self):
        print("merge sort")
class QS:
    def strategy(self):
        print("quick sort")
sorters=[BS(),MS(),QS()]
for sorter in sorters:
    sorter.strategy()
           #vs
class Sorter:
    def __init__(self, strategy):
        self.strategy = strategy
    def change(self, strategy):
        self.strategy = strategy
    def perform(self):
        self.strategy.strategy()
class BS:
    def strategy(self):
        print("bubble sort")
class MS:
    def strategy(self):
        print("merge sort")
class QS:
    def strategy(self):
        print("quick sort")
s = Sorter(BS())
s.perform()
s.change(MS())
s.perform()
s.change(QS())
s.perform()

# Q8. Create:
# Base Account → withdraw()
# Subclass SavingsAccount → modifies withdraw()
# Subclass PremiumSavingsAccount → overrides again but calls parent using super()
# Show how polymorphism works across multiple levels.

class Account:
    def withdraw(self, amount):
        print(f"Withdrawing {amount} from Account")
class SavingsAccount(Account):
    def withdraw(self, amount):
        print(f"Withdrawing {amount} from SavingsAccount")
class PremiumSavingsAccount(SavingsAccount):
    def withdraw(self, amount):
        super().withdraw(amount)
        print(f"cashback applied for withdrawal of {amount}")
accounts=[Account(),SavingsAccount(),PremiumSavingsAccount()]
for account in accounts:
    account.withdraw(100)

# Q9. Create a function draw(shape) that works for objects of classes Circle, Square, and
# Rectangle, each implementing a draw() method. Add another unrelated class Car with draw()
# and pass it — what happens and why?

class circle:
    def draw(self):
        print("draw a circle")
class square:
    def draw(self):
        print("draw a square")
class rectangle:
    def draw(self):
        print("draw a rectangle")
class car:
    def draw(self):
        print("draw a car")
def draw(shape):
    shape.draw()
l=[circle(),square(),rectangle(),car()]
for i in l:
    draw(i)

# Q10. Design a polymorphic system for payment handling (UPI, Card, Cash) — all have a pay() method.
# Now implement a version that checks types explicitly using isinstance() before calling pay().
# Compare both designs and explain why one breaks the spirit of polymorphism.

class cardpayment:
    def pay(self):
        print("Paid through card")
class upipayment:
    def pay(self):
        print("Paid through upi")
class cashpayment:
    def pay(self):
        print("Paid through cash")
def fun(mode):
    if isinstance(mode,cardpayment):
        mode.pay()
    elif isinstance(mode,upipayment):
        mode.pay()
    elif isinstance(mode,cashpayment):
        mode.pay()
l=[cardpayment(),upipayment(),cashpayment()]
for i in l:
    fun(i)
