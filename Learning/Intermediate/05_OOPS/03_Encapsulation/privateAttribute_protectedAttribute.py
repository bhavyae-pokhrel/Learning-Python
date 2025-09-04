# Wrapping of data && methods into a single unit is called encapsulation.
# It restricts direct access to some of the object's components and can prevent the accidental modification of data.
# This is usually done by making attributes or methods private (not accessible from outside the class) by adding a double underscore prefix __ before their names.

class Employee:
    """Employee Class Created""" 
    Boss="Jai"
    def __init__(self,sal,age):
        self.__salary=sal          #^ private attribute(double underscore)
        self.__age=age             
        
    
    def display(self):
        print(f"salary is {self.__salary} and age is {self.__age}")

   
    def get_salary(self):    
        return self.__salary 

   
    def set_salary(self,sal):
        self.__salary=sal

e1=Employee(24000,21)
e1.get_salary()
e1.set_salary(30000)
print(e1.get_salary()) #!30000

#^ Property decorator also used to get/set private attribute o/p same but access method is differ
class Person:
    def __init__(self, name, age):
        self._name = name
        self._age = age

    @property   #! Getter
    def age(self):
        return self._age

    @age.setter    #! Setter
    def age(self, value):
        if value < 0:
            raise ValueError("Age cannot be negative")
        self._age = value

p = Person("Bhavyae", 20)
print(p.age)   # calls getter
p.age = 25     # calls setter
p.age=-5       # ERROR









class Protected:
    def __init__(self, salary):
        self._salary = salary  #^ protected attribute(double underscore)

e = Protected(50000)
print(e._salary)   #! ✅ Works, but ⚠️ not recommended