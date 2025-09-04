#Closure-> allow inner function to access variables from the outer function 
# even after outer function has finished executing

# Conditions for a closure:
# 1. You must have a nested function.
# 2. The inner function must refer to a variable from the outer function.
# 3. The outer function must return the inner function.


def outer_function(msg):  
    message = msg         

    def inner_function(): 
        print(message)  
    return inner_function 


closure_example = outer_function("Hello Closure!") #! After this line space allocate to outer_function is free
closure_example()  #! Even though outer_function is finished, "message" is remembered


def counter():
    count = 0   

    def increment():
        nonlocal count   # ! use nonlocal/global to modify the outer function variable
        count += 1
        return count
    return increment

c = counter()
print(c())  # 1
print(c())  # 2
print(c())  # 3






#Aliasing a Function
#Aliasing a function simply means giving an existing function another name

def greet(name):
    return f"Hello, {name}!"

welcome = greet  #! Both function refer same memory location

print(greet("Bhavyae"))   # Hello, Bhavyae!
print(welcome("Bhavyae")) # Hello, Bhavyae!

