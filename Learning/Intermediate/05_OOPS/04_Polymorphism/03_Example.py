#Polymorphism: Many forms, 
# Example: 
#! 1.Method Overloading===> len("Hello")[count no. of chars]  len([1,2,3,4,5]) [count num of items]  
#! 2.Operator overloading==> 1. print(1+2)   print("Hello"+"World")   print([1,2,3]+[4,5,6])




#& Polymorphism +Inheritance (Method Overriding)

class Vechile:
    def __init__(self,name,color,price):
        self.name=name
        self.color=color
        self.price=price
    def showDetails(self):
        print(f"Name:{self.name}, Color:{self.color}, Price:{self.price}")
    
    def max_speed(self):
        print("Max Speed is 100kmph")
    
    def gear(self):
        print("Gear change to 5")

class Car(Vechile):
    def max_speed(self):
        print("Max Speed is 180kmph")
    
    def gear(self):
        print("Gear change to 6")


v1=Vechile("Bike","Red",100000)
v1.showDetails() # Name:Bike, Color:Red, Price:100000
v1.max_speed()   #! Max Speed is 100kmph (Same metod name but behave different )
v1.gear()        # Gear change to 5

c1=Car("Audi","Black",5000000)
c1.showDetails() # Name:Audi, Color:Black, Price:5000000 
#^ Car does not have __init__ so it goes not parent __init__ if Car mention __init__ it need to call Parent.__init__ as well

c1.max_speed()   
#^ Max Speed is 180kmph (Same metod name but behave different=Ploymorphism) && Child max_speed ,gear override the Parent  max_speed ,gear method







#& Operator Overloading Example
# Dunder (Magic) Functions let us redefine how operators work for objects.
# Common dunder methods: __add__, __sub__, __mod__, __pow__, __lt__, __le__, __eq__, __ne__, __gt__, __ge__ ...

class Complex:
    def __init__(self, real, img):
        self.real = real
        self.img = img

    def showNumber(self):
        print(f"{self.real},{self.img}j")

    #! Overloading + operator
    #! num1 + num2  --->  num1.__add__(num2)  ---> calls this method
    def __add__(self, num2):
        newReal = self.real + num2.real
        newImg = self.img + num2.img
        return Complex(newReal, newImg)

    #! Overloading - operator
    #! num1 - num2  --->  num1.__sub__(num2)  ---> calls this method
    def __sub__(self, num2):
        newReal = self.real - num2.real
        newImg = self.img - num2.img
        return Complex(newReal, newImg)


num1 = Complex(4, 3)
num1.showNumber()   # 4,3j

num2 = Complex(5, 8)
num2.showNumber()   # 5,8j

# Demonstrating operator overloading
num3 = num1 + num2   #! '+' is translated into __add__
num3.showNumber()    # 9,11j

num3 = num1 - num2   #! '-' is translated into __sub__
num3.showNumber()    # -1,-5j


#& Method Overloading (not purely exist in Python but in C++,Java...)

class Addition:
    def add(self, a, b):
        return a + b
     
    def add(self, a, b, c):
        return a + b + c

a=Addition() 
a.add(2,3,4)        #! This will work
#print(a.add(2,3))  #! This will give error as only last defined   


#^ So, we can achieve method overloading in Python by using default arguments && *args

class Calculator:
    def add(self, a=0, b=0, c=0):
        return a + b + c

calc = Calculator()
print(calc.add(2, 3))       # 5
print(calc.add(2, 3, 4))    # 9
print(calc.add())           # 0

class Calculator:
    def add(self, *args):
        return sum(args)

calc = Calculator()
print(calc.add(2, 3))       # 5
print(calc.add(2, 3, 4))    # 9
print(calc.add(1, 2, 3, 4)) # 10