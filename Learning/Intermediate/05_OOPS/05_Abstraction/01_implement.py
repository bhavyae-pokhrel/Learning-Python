from abc import ABC,abstractmethod
#^ from  @abstractmethod  we know all child class must implement this method, 
#^ which improve readability &&  easy to understand 

class Car(ABC):
    @abstractmethod 
    def mileage(self):  #! Abstract Method (all child class implement this method)
        pass

    def showDetails(self):  #! concrete  method (all child class use this method)
        print("This is a Car")

class Maruti(Car):
    def mileage(self): 
        print("Maruti Mileage is 40kmph")

class TATA(Car):
    def mileage(self):  
        print("TATA Mileage is 50kmph")

#c1=Car() #^ can't create object of abstract class

m1=Maruti()
m1.mileage()  # Maruti Mileage is 40kmph
m1.showDetails() # This is a Car

t1=TATA()
t1.mileage()  # TATA Mileage is 50kmph
t1.showDetails() # This is a Car





#& Interface is a abstract class which have only abstract methods not concrete methods
class PaymentGateway(ABC):
    
    @abstractmethod
    def pay(self, amount): #! only abstract method present
        pass
    
    @abstractmethod
    def refund(self, amount):
        pass