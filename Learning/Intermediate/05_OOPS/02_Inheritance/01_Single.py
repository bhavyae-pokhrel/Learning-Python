
class Parent:
  def __init__(self,name):
    self.name=name

  def print_parent(self):
    print(f"Parent Name is {self.name}")


class Child(Parent):
   def __init__(self,name,name1):
     self.name1=name1
     Parent.__init__(self,name) #! call parent class

   def print_child(self):
     print(f"Child Name is",self.name1)

c1=Child("Narayan","Bhavyae")
c1.print_parent()
c1.print_child()


p1=Parent("Narayan")
p1.print_parent()





class Vechile:
  def __init__(self,name,color,price):
    self.name=name
    self.color=color
    self.price=price
  def showDetails(self):
    print(f"Name:{self.name}, Color:{self.color}, Price:{self.price}")
  
  def max_spped(self):
    print("Max Speed is 100kmph")
  
  def gear(self):
    print("Gear change to 5")

class Car(Vechile):
  def max_spped(self):
    print("Max Speed is 180kmph")
  
  def gear(self):
    print("Gear change to 6")


v1=Vechile("Bike","Red",100000)
v1.showDetails() # Name:Bike, Color:Red, Price:100000
v1.max_spped()   # Max Speed is 100kmph
v1.gear()        # Gear change to 5

c1=Car("Audi","Black",5000000)
c1.showDetails() # Name:Audi, Color:Black, Price:5000000 
#^ Car does not have __init__ so it goes not parent __init__ if Car mention __init__ it need to call Parent.__init__ as well

c1.max_spped()   #Max Speed is 180kmph
c1.gear()        # Gear change to 6