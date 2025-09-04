#MethodOverride:= When a child class defines a method with the same name as the parent class, 
# the child’s method overrides the parent’s version.

class Animal:
    def sound(self):
        print("Animals make different sounds")

class Dog(Animal):
    def __init__(self):
        super().__init__()

    def sound(self): #!Dog overrides the sound() method of Animal.
        print("Dog barks")


a = Animal()
a.sound()  

d = Dog()
d.sound()  #^ Dog barks (Parent class method overridden by child class)