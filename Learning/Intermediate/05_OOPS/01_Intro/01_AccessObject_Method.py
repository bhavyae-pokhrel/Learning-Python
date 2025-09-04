class Employee:
    """Employee Class Created""" #! should first otherwise Employee.__doc__--> None
    Boss="Jai"
    def __init__(self,sal,age): #!constructor 
        self.salary=sal
        self.age=age
    
    def __del__(self): #! Destructor
        print(f"Destructor called, {self.name} is deleted")
    
    def display(self):
        print(f"salary is {self.salary} and age is {self.age}")

e1=Employee(24000,21)
e2=Employee(54000,28)
e3=Employee(52423,27)

del e3 #! call destructor


print(e1,e1.__dir__) # m/m location   all magic function (__le__,__str__,__dir__)
print(e1.__dict__)   #^ {'salary': 24000, 'age': 21}

print('Object Attribute Before Update ',e1.salary) #! get attribute
e1.salary=40000                                    #! update attribute
print('Object Attribute After Update ',e1.salary)

e1.Boss="Kamal"                                    #! create attribute Boss for e1
Employee.Boss="Ansh"                               # change for all object
print(e1.Boss,e2.Boss) #^ Kamal Ansh   (object>class)

del e1.age                                             #! delete attribute 
#print(e1.age) ERROR


#^ BUILTIN FUNCTION 
print('is e2 object belong to Employee class',isinstance(e2,Employee)) #True #!Is e2 object belong to Employee class

print(getattr(e2,'age'))   #! get attribute
setattr(e2,'age','30')     #! set attribute

print(e2.__dict__) # {'salary': 54000, 'age': '30'}
delattr(e2,'age')          #! delete attribute
print(e2.__dict__) # {'salary': 54000}

print(hasattr(e2,'age')) # False  #! has attribute


print(Employee.__dict__)    # {'__module__': '__main__', '__firstlineno__': 1, 'Boss': 'Ansh'.....}
print(Employee.__doc__)     # Employee Class Created
print(Employee.__name__)    # "Employee"          #! super useful in logging, debugging ...
print(Employee.__module__)  # "__main__"
print(Employee.__bases__)   # (<class 'object'>,) #! parent class