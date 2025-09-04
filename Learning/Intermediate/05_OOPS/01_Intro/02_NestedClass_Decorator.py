#! without Student DOB not exist ===> example of Nested Class
class Student:
    def __init__(self, name, age,dd,mm,yyyy):
        self.name=name
        self.age=age
        self.dob=self.DOB(dd,mm,yyyy) #! Creating object of nested class DOB
    
    def showStudent(self):
        print(f"Name is {self.name}, Age is {self.age}")
        self.dob.showDOB() #! Accessing method of nested class DOB

    class DOB:
        def __init__(self,dd,mm,yyyy):
            self.date=dd
            self.month=mm
            self.year=yyyy
        def showDOB(self):
            print(f"DOB is {self.date}-{self.month}-{self.year}")

s1=Student("John",20,15,8,2000)
s1.showStudent()
print(s1.dob.date)  #15



#^To use another object as function we need to use __call__
class Decorator:
    def __init__(self,func):
        self.function=func

    def __call__(self,a,b):
        return self.function(a,b)**2 #! need to use add() object as function


def add(a,b):
    return a+b


sum_square=Decorator(add) 
print(sum_square(1,2))  