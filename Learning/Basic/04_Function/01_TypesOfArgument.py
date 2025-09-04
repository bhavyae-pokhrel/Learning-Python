
def void_func():
    print("Hello, welcome to Python!")

def calc(a, b):
    return a+b, a-b, a*b

def func1(country="India"): #! Default Parameter
    return f"I am from {country}"


#^ NOTE--->default parameters must come after non-default parameters.
#^ WRONG-->func3(child3='a',child1,child2)  func1(child3,child1='a',child2):
#^ CORRECT-> func4(child3,child1,child2='a')
def func2(child3,child1,child2): 
    return f"youngest child is {child3}, oldest child is {child1} and middle one is {child2}"




#^ *args → gathers extra positional args → tuple
#^ **kwargs → gathers extra keyword args → dict
#^ ORDER--> positional → *args → default → **kwargs
def mixed(a, b, *args, country="India", **kwargs):

    print("a:", a)
    print("b:", b)
    print("*args:", args)       #!  (3, 4, 5)
    print("country:", country)  
    print("**kwargs:", kwargs)  #!  {'name': 'Emma', 'age': 20}







if __name__=="__main__":
    try:
        void_func()

        s, d, p = calc(5, 3) #! positional argument
        print(s, d, p)

        print(func1())
        print(func1("Nepal"))

        print(func2(child1="A",child2="B",child3="C")) #! keyword arguments 
        #! not fixed order of arguments but name should same

        mixed(1, 2, 3, 4, 5, country="Nepal", name="Emma", age=20)

        

    except Exception as e:
        print(f"Error is {e}")
