# Decorator-> Function which takes other functions as input, add additional functionalities and return it.
# Decorator is used concept the of closure

def three_sum(two_sum):
    def inner():
        result=two_sum()                           #! existing functionalities
        num3=float(input("Enter the third value")) #! add new functionalities
        return result + num3
    return inner

def two_sum():
    num1=float(input("Enter the first value"))
    num2=float(input("Enter the second value"))
    return num1+num2

output=three_sum(two_sum)
print("Output:", output())




def three_sum(two_sum):
    def inner():
        result=two_sum()                           #! existing functionalities
        num3=float(input("Enter the third value")) #! add new functionalities
        return result + num3
    return inner

@three_sum #! jis function ko modify karna uske upar @
def two_sum():
    num1=float(input("Enter the first value"))
    num2=float(input("Enter the second value"))
    return num1+num2

print("Output:", two_sum())



#^ NOT DECORATOR
# def three_sum(result):                     
#     num3=float(input("Enter the third value"))
#     return result + num3
    

# def two_sum():
#     num1=float(input("Enter the first value"))
#     num2=float(input("Enter the second value"))
#     result=num1+num2
#     return three_sum(result) #^ return is important here as well 
#     #! Output------>two_sum()------>three_sum()------> result + num3
#     #!       <------         <---------         <-------- pass the value
# print("Output:", two_sum())