class Parent1:
    def __init__(self,name1):
        self.name1=name1
        print("Parent1 call")

    def print1(self):
        print(f"Name of Parent1 is {self.name1}")



class Parent2:
    def __init__(self,name2):
        self.name2=name2
        print("Parent2 call")

    def print2(self):
        print(f"Name of Parent1 is {self.name2}")


class Child(Parent1,Parent2):
    def __init__(self,name1,name2):
        Parent2.__init__(self,name2)  #! can be do using super() as well
        Parent1.__init__(self,name1)
        #^ This order depend which parent call first 
        #^ Here Parent2 call first---> Parent2 call print,  Then Parent1 call print
        

c1=Child("A","B")
c1.print1()
c1.print2()
#! Parent2 call
#! Parent1 call
#! Name of Parent1 is A
#! Name of Parent1 is B
