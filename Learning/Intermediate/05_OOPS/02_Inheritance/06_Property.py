class Student:
    def __init__(self,phy,chem,math):
        self.phy=phy
        self.chem=chem
        self.math=math

   
    def average(self):
        return (self.phy+self.chem+self.math)/3

s1=Student(88,81,90)
print(int(s1.average()))

s1.phy=70 #! update object attribute
print(int(s1.average()))
