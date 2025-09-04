#! Dunder Method =: IT Work as operator overloading

#^ __init__ --> Constructor && ^ __del__ --> Destructor
class Employee:
  """Employee Class Created""" 

  Boss="Jai"
  def __init__(self,sal,age): 
    self.salary=sal
    self.age=age
  
  def __del__(self): #! Destructor create(print at end of each code present in this page)
    print(f"Destructor called, {self.age} is deleted")
  
  def display(self):
    print(f"salary is {self.salary} and age is {self.age}")
 
e1=Employee(24000,21) #^ call __new__() to create object 
e2=Employee(54000,28) #! call constructor
e3=Employee(52423,27) #! call constructor
del e3                #! call destructor











#^ __str__ --> String Representation of Object

class Cart:
  pass
c1=Cart()
print(c1) #<__main__.Cart object at 0x0000018DAE436A50>  #! print internal execute method __str__ 

class Cart:
  def __init__(self):
    print("Cart Object Created")
  def __str__(self):   #! When we print object it will call this method
    return "This is Cart Object"

c1=Cart() # call __init__
print(c1) #! print object  call __str__




#^ __len__ --> Length of Object
class Cart:
  def __init__(self,item1,item2,item3):
    self.clothes=item1
    self.electronics=item2
    self.food=item3 

c1=Cart(["Shirt","Jeans"],["Mobile","Laptop"],["Rice","Wheat"])
#print(len(c1)) # TypeError: object of type 'Cart' has no len() #! print internal execute method __len__


class Cart:
    def __init__(self, clothes, electronics, food):
      self.clothes = clothes
      self.electronics = electronics
      self.food = food  

    def __len__(self):
      return len(self.clothes) + len(self.electronics) + len(self.food)

    def __str__(self):
      return f"Cart with {len(self)} items"


c1 = Cart(["Shirt", "Jeans"], ["Mobile", "Laptop"], ["Rice", "Wheat", "Oil"] )

print(len(c1))   # 7                   #! Call __len__ method to get total items
print(c1)        #"Cart with 7 items"  #! Calls __str__ method
print("Clothes:", c1.clothes, "Electronics:", c1.electronics, "Food:", c1.food)     


#^ add
#^ CASE A: Only for 2 objects

class Book:
    def __init__(self, title, author, price):
      self.title = title
      self.author = author
      self.price = price

    def __add__(self, other):   
      return self.price + other.price
   

    def __str__(self):
        return f"{self.title} by {self.author}, Price: {self.price}"

b1 = Book("Book A", "Author A", 300)
b2 = Book("Book B", "Author B", 450)
print(b1)      # Book A by Author A, Price: 300  #! Call __str__ method
print(b1+b2)   #  750                            #! Call __add__ method   


#^ CASE B: For any number objects
class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def __add__(self, other): 
      new_title = f"{self.title} & {other.title}"
      new_author = f"{self.author}-{other.author}"
      new_price = self.price + other.price
      return Book(new_title, new_author, new_price) 
      #! return new Book object(Book A & Book B & Book C, Author A-Author B-Author C, 1250)
     

    def __str__(self):
        return f"{self.title} by {self.author}, Price: {self.price}"

b1 = Book("Book A", "Author A", 300)
b2 = Book("Book B", "Author B", 450)
b3 = Book("Book C", "Author C", 500)

b4=b1+b2+b3
print(b4,b4.price) #Book A & Book B & Book C by Author A-Author B -Author C, Price: 1250  1250



#^gt(greater than)    ge(greater equal) 
class Book:
  def __init__(self, title, author, price):
    self.title = title
    self.author = author
    self.price = price

  def __gt__(self, other):   
    if isinstance(other, Book):
      return self.price > other.price
       
  def __str__(self):
    return f"{self.title} by {self.author}, Price: {self.price}"

b1 = Book("Book A", "Author A", 300)
b2 = Book("Book B", "Author B", 450)
b3 = Book("Book C", "Author C", 600)

print(b1 > b2)        # False
print(b2 > b1)        # True

print(b3 > b2 > b1)   # True (600 > 450 and 450 > 300)
print(b1 > b2 > b3)   # False

books = [b1, b2, b3]
expensive = max(books)  # calls __gt__ internally
print("Most expensive:", expensive) #!Most expensive:  Book C by Author C, Price: 600


#^ Callable(method which have __call__ method)  
x=243

def add(a,b):
  return a+b
print(add(19,54)) # 73  #! Call------> add.__call__(19,54) # 73

class Add:
  def __init__(self,a,b):
    self.a=a
    self.b=b
a1=Add(19,54)
print(callable(a1)) 
print(callable(x),callable(add),print(callable(a1)))   # False True #!False

#^ Class with __call__ method became callable( syntax to access method is different )
class Add:
  def __init__(self,a,b):
    self.a=a
    self.b=b
  def __call__(self):   #! When we call object it will call this method
   print("Hello from __call__ method")
   return self.a+self.b

a1=Add(19,54)
print(a1()) # Hello from __call__ method 73  #! a1.__call__() method
print(callable(a1))  #!True 