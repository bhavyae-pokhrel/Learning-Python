#! Generator=> Each time the function is called, it pauses at yield and resumes from there on the next call.
#! Like list it doesn't store value in memory. It used for large and complex data
#! where function suspends until next value is requested

def my_generator():
    for i in range(5000):
        yield i   #^ return--replace-->yield(it return generator which suspend the execution)

gen=my_generator()
print(next(gen)) #! 0
print(next(gen)) #! 1

for j in range(10): #^ it fast because it does not store in memory like list
    print(next(gen)) #! 3 4 5 6 ...11



nums = [1, 2, 3, 4, 5]
def list_gen(lst):
    for item in lst:
        yield item

g = list_gen(nums)

print(next(g))  #! 1  Manaul Control same performance && same memory space  with for loop
print(next(g))  #! 2

for ele in g:
    print(ele) #! Automated


#^ Generator Expression====>[list Comphensive]--->(Generator Expression)
gen_exp1 = (x**2 for x in range(5))
print(gen_exp1)   # !<generator object ...>

for value in gen_exp1:
    print(value)


gen_exp2=(print(x, end=" ") for x in range(0,11) if x%2==0)
for value in gen_exp2:
    print(value)


gen_exp3=("even" if x%2==0 else "Odd" for x in range(0,11))
for value in gen_exp3:
    print(value)