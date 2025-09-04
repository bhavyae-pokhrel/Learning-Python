#^ Proprty Decorator(use for attribute that depend on other attribute)

class Student:
    def __init__(self,phy,math,chem):
        self.phy=phy
        self.math=math
        self.chem=chem
        self.precentage=str((self.phy+self.math+self.chem)/3)+"%"
    
    def calPercentage(self):
       self.precentage=str((self.phy+self.math+self.chem)/3)+"%"

stu1=Student(90,80,70)
print(stu1.precentage) # 80.0%
stu1.phy=93
stu1.calPercentage() # 81.0%
print(stu1.precentage)    


class Student:
    def __init__(self,phy,math,chem):
        self.phy=phy
        self.math=math
        self.chem=chem
    
    @property
    def precentage(self):    #! make method as attribute using property
       return str((self.phy+self.math+self.chem)/3)+"%"

stu1=Student(90,80,70)
print(stu1.precentage) # 80.0%
stu1.phy=93
print(stu1.precentage) #81.0% #! no need to call calPercentage() again and again



#^ Property also used for get/set private attribute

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