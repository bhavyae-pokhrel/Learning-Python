#! Iterator doesn't store like list but element are generate as they are requested which result improve performance and save memory

# iteration-> process of taking each item of something one after another===> for ele in data: print(ele)
# iterator-> object that allow to traverse without storing the data in memory===> for loop internally create object that traverse list
# iterable-> jiske upar iteration hota ha data===list, tuple, dict, str, etc. 

# How to check whether an object is iterable or not==># check magic method (__iter__) OR  Run for loop if run without error then iterable
# How to check whether an object is iterator or not==> check magic method(__iter__ && __next__)

# Every iterator is iterable You can loop on every iterator

L=[1,2,3,4]     # range(1,5) consume less space (sys.getsizeof(L))  #!iterable but not iterator  
iter_obj=iter(L) #! iter_obj.__iter__()           #!iterable && iterator 
print(iter_obj,type(iter_obj),id(iter_obj)) #<list_iterator object at ... ><class 'list_iterator'> #! remember the last iteration

print(dir(L),dir(iter_obj)) #^ check all magic method and use it

print(next(iter_obj))#! 10  OR iter_obj.__next__()
print(next(iter_obj))#! 20

for ele in iter_obj:
    print(ele) #! 30 40

