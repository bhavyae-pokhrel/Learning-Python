class Parent1:
    def __init__(self, name1):
        self.name1 = name1

    def print1(self):
        print(f"Name of Parent1 is {self.name1}")


class Parent2(Parent1):
    def __init__(self, name1, name2):   
        super().__init__(name1)               #!Parent1.__init__(name1) not better way
        self.name2 = name2

    def print2(self):
        print(f"Name of Parent2 is {self.name2}")


class Child(Parent2):
    pass

# Create an instance of Parent2 with both names
c1 = Parent2("A", "B")
c1.print1()  # Output: Name of Parent1 is A
c1.print2()  # Output: Name of Parent2 is B

# Create an instance of Child
c2 = Child("X", "Y")
c2.print1()  # Output: Name of Parent1 is X
c2.print2()  # Output: Name of Parent2 is Y

