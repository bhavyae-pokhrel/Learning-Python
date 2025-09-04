class Parent:
    fixed = "ABC"

    @staticmethod
    def start():
        print("Start method call")

    def __init__(self, name):
        print("Parent Class Start")
        self.name = name

    def print(self):
        print(f"Parent name is {self.name}")


class Child1(Parent):
    def __init__(self, name):
        print("Child1 Class Start")
        super().__init__(name)
        #super().print()


class Child2(Parent):
    def __init__(self, name):
        print("Child2 Class Start")
        super().__init__(name)
       # super().print()


p1 = Parent("Narayan")
c1 = Child1("Bhavyae")
c2 = Child2("Bhuvesh")

c1.start()
c2.start()
c1.print()
c2.print()

print(c1.fixed)
print(c2.fixed)

# Parent Class Start
# Child1 Class Start
# Parent Class Start
# Child2 Class Start
# Parent Class Start
# Start method call
# Start method call
# Parent name is Bhavyae
# Parent name is Bhuvesh
# ABC
# ABC
# Start method call
# Start method call
# Parent name is Bhavyae
# Parent name is Bhuvesh
# ABC
# ABC