# 1. Create a class Person whose constructor takes age as an argument. Raise a
# ValueError if the age is less than 0.

class Person:
    def __init__(self,age):
        if age<0:
            raise ValueError("age must be greater than 0")
        self.age = age
try:
    p1=Person(5)
    print(p1.age)
    p2=Person(-6)
except ValueError as e:
    print("Error",e)

# 2.Write a function named find_length(obj) that uses a loop to calculate the
# length of the given object without using the built-in len() function. The
# function should return the calculated length if the object is iterable. If a
# non-iterable object such as an integer is passed, the function should raise and
#handle a TypeError, and print an appropriate error message explaining what
# happens when an integer is sent as input.

def find_length(obj):
    try:
        count=0
        for _ in obj:
            count+=1
        return count
    except TypeError as e:
        print("obj is not iterable")
        print(e)
print(find_length("hello"))
print(find_length([1, 2, 3, 4]))
find_length(10)


# 3.Create a class Student with an attribute marks. Implement a method
# set_marks(marks) that raises a ValueError if marks are not in the range 0 to 100.

class Student:
    def __init__(self,marks):
        self.set_marks(marks)
    def set_marks(self,marks):
        if marks<0 or marks>100:
            raise ValueError("marks must be between 0 and 100")
        self.marks = marks
try:
    s1=Student(80)
    print(s1.marks)
    s2=Student(-20)
except ValueError as e:
    print("Error",e)


# 4.Create a custom exception named InvalidAgeError. Create a class Voter with a
# method check_eligibility(age) that raises this exception if age is less than 18.

class InvalidAgeError(Exception):
    pass
class Voter:
    def check_eligibility(self,age):
        if age<18:
            raise InvalidAgeError("age must be greater than 18")
        print("Eligible to Vote")
try:
    v1=Voter()
    v1.check_eligibility(15)
    v1.check_eligibility(20)
except InvalidAgeError as e:
    print("Error",e)

# 5.Create a class BankAccount with an attribute balance. Implement a method
# withdraw(amount) that raises an exception if the withdrawal amount is greater
# than the available balance

class BankAccount:
    def __init__(self,balance):
        self.balance=balance
    def withdraw(self,amount):
        if amount>self.balance:
            raise ValueError("amount must be less than or equal to balance")
        self.balance -= amount
        print("Withdrawal successful")
        print("Remaining Balance:", self.balance)
try:
    b1=BankAccount(10000)
    b1.withdraw(100)
    b1.withdraw(20000)
except ValueError as e:
    print("Error",e)

# 6. Create a class PasswordValidator with a method validate(password). Raise an
# exception if the password length is less than 8 characters.

class PasswordValidator:
    def validate(self,password):
        if len(password)<8:
            raise ValueError("Password must be equal to 8 characters")
        print("Password Validated")
        self.password=password
try:
    p1=PasswordValidator()
    p1.validate("sireesha")
    p1.validate("1234")
except ValueError as e:
    print("Error",e)

# 7. Create a class UserInput with a method get_integer(value). Handle ValueError
# and TypeError using separate except blocks.

class UserInput:
    def get_integer(self,value):
        try:
            num = int(value)
            print("Valid integer:", num)
        except ValueError:
            print("Error: ValueError - cannot convert to integer")
        except TypeError:
            print("Error: TypeError - invalid type provided")
u = UserInput()
u.get_integer('25')
u.get_integer("abe")
u.get_integer(None)

# 8.Create a base class Shape with a method area() that raises
# NotImplementedError. Create a child class Rectangle that overrides and
# implements the area method.

class Shape:
    def area(self):
        raise NotImplementedError("Implement area method")
class Rectangle(Shape):
    def __init__(self,length,width):
        self.length=length
        self.width=width
    def area(self):
        return self.length*self.width

try:
    r=Rectangle(10,20)
    print(r.area())
except NotImplementedError as e:
    print("Error",e)
try:
    s=Shape()
    print(s.area())
except NotImplementedError as e:
    print("Error",e)

# 9.Create a class Service with a method that calls another method which raises an
# exception. Catch and handle the exception in the Service class.

class Service:
    def m1(self):
        raise ValueError("Service must be implemented by a method")
    def m2(self):
        try:
            self.m1()
            print("method excuted successfully")
        except ValueError as e:
            print("Error",e)
s= Service()
s.m2()

# 10.• Create a class Transaction with a method process() that uses try, except, and
# finally blocks to ensure a cleanup message is always printed

class Transaction:
    def process(self):
        try:
            amount=100000
            balance=2000
            if amount>balance:
                raise ValueError("Insufficient balance for transaction")
            print("Transaction successfully completed")
        except ValueError as e:
            print("Error",e)
        finally:
            print("cleanup message")
t1= Transaction()
t1.process()

# 11. Create a class LoginSystem with a method login(password) that raises an
# exception for an incorrect password and handles the exception outside the class.

class InvalidPasswordError(Exception):
    pass
class LoginSystem:
    def login(self,password):
        correct_password = "1234"
        if password!= correct_password:
            raise InvalidPasswordError("Incorrect password")
        print("Login successful")
system = LoginSystem()
try:
    system.login("wrongpass")
except InvalidPasswordError as e:
    print(e)
try:
    system.login("admin123")
except InvalidPasswordError as e:
    print(e)