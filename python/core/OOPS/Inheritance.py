 # 1. Create a base class Animal with a method sound(). Create a derived class Dog
#  that overrides the sound() method. Demonstrate method overriding.

class animal:
    def sound(self):
        print("animals are making sound")
class dog(animal):
    def sound(self):
        print("dogs are making sound")
        super().sound()
obj=dog()
obj.sound()

# 2. Create class A with method show(). Create class B(A) that overrides show() and
#also calls the parent method using super()

class A:
    def show(self):
        print("A is showing")
class B(A):
    def show(self):
        print("B is showing")
        super().show()
obj=B()
obj.show()

# 3. Create multi-level inheritance with classes A → B → C, each having a method
#display() printing the class name. Create object of C and call display(),
#showing method resolution

class A:
    def display(self):
        print("A is displaying")
class B(A):
    def display(self):
        super().display()
        print("see the results")
class C(B):
    def display(self):
        super().display()
        print("print the results")
obj=C()
print(C.mro())
obj.display()

# 4. Implement hierarchical inheritance using a base class Vehicle and two child
#classes Car and Bike, each defining a method wheels()

class vehicle:
    def wheels(self):
        print("vehicles are transport")
class car(vehicle):
    def wheels(self):
        print("cae has 4 wheels")
class bike(vehicle):
    def wheels(self):
        print("bike has 2 wheels")
v=vehicle()
v.wheels()
v1=car()
v1.wheels()
v2=bike()
v2.wheels()

# 5. Create class Employee with an instance method salary(). Create class
#Manager(Employee) that overrides salary() and adds an incentive. Demonstrate
#both outputs.

class employee:
    def __init__(self,base_salary):
        self.base_salary=base_salary
    def salary(self):
        return self.base_salary
class manager(employee):
    def __init__(self,base_salary,incentive):
        super().__init__(base_salary)
        self.incentive=incentive
    def salary(self):
        return self.base_salary+self.incentive
e=employee(5000)
print(e.salary())
m=manager(500000,20000)
print(m.salary())

# 6. Create class University with a class variable and a class method. Inherit it
#into class College and access the parent’s class variable from the child class

class University:
    name="KLU"
    @classmethod
    def show_university(cls):
        print(cls.name)
class college(University):
    def show_university(self):
        print(self.name)
        super().show_university()
c=college()
c.show_university()

# 7. Create class MathOps with a static method add(a, b). Create class
#AdvancedOps(MathOps) and use the static method without overriding it.

class MathOps:
    @staticmethod
    def add(a,b):
        return a+b
class AdvanceOps(MathOps):
    pass
m=AdvanceOps.add(7,8)
m1=MathOps.add(5,4)
print(m)
print(m1)

# 8. Create two classes Father and Mother, both defining a method skills(). Create
#class Child(Father, Mother) and check which skills() runs using MRO.

class Father:
    def skills(self):
        print("Father is reading")
class Mother:
    def skills(self):
        print("Mother is writing")
class Child(Father, Mother):
    pass
obj=Child()
obj.skills()
print(Child.mro())

# 9. Create class Person with a constructor __init__(name). Create class
#Student(Person) with constructor __init__(name, roll). Use super() to call the
#parent constructor

class Person:
    def __init__(self,name):
        self.name=name
class Student(Person):
    def __init__(self,name,rollno):
        super().__init__(name)
        self.rollno=rollno
s=Student("siri",43)
print(s.name)
print(s.rollno)



#.