#^ Dynamic DataType
data="Bhavyae" 
print(data,type(data)) #! check datatype
data=23
print(data,type(data)) #23 <class 'int'>

#^ Type-Conversion
data=str(data)        #! int() float() bool() 
print(data,type(data)) #23 <class 'str'>

#^ Input
info=input("Enter the data: ") #!NOTE--->input() always return str
print(info,type(info)) # 34 <class 'str'>

#^ Operators
a=1 , b=0 
print(a or b, a and b, not a)
a=34, b=5
a+=b
print(a**b) # power

#^ ternary operator
x = 10
result = "Even" if x % 2 == 0 else "Odd"
print(result) 