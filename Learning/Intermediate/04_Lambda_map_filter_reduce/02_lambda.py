# Why Use Lambda Functions?
# The power of lambda is better shown when you use them as an anonymous function inside another function.


from functools import  reduce
if __name__=="__main__":
    try:

        sq=lambda x: x**2
        print(sq(9))

        add=lambda a,b:a+b
        print(add(22,87))

        add_sub=lambda a,b: (a+b,a-b)#! lambda return single value to return multi value convert into list/tuple
        print(add_sub(22,87)) # (109, -65)

        #^ sort+lambda   sorted w.r.t  last_name
        def last_name(name):
            return name.split()[1]
        
        data=['Shubham Gill', 'Rohit Sharma', 'Virat Kohli', 'Suresh Raina', 'Ishan Kishan', 'Sachin Tendulkar']
        print('sorted w.r.t  last_name using function',sorted(data,key=last_name))
        print('sorted w.r.t  last_name using lambda',sorted(data,key=lambda name:name.split()[1])) #^ using lambda


        #^ Nested Lambda
        def outer():
            def add(num1,num2):
                return num1+num2
            return add
        sum=outer()
        print(sum(3,4))

        def outer1():
            add1= lambda num1,num2:num1+num2
            return add1
        sum1=outer()
        print(sum1(3,4))
        
        
        outer2=lambda: lambda num1,num2:num1+num2
        sum2=outer2()
        print('Nested Lambda',sum2(3,4))


        #^ lambda +(if-else/list comphensive)
        num1=90
        num2=98
        max= lambda n1,n2 : n1 if n1>=n2 else n2
        print(max(num1,num2))


        #^ lambda+(map/filter/reduce)

        #^ Map on List && return List,Dict
        lt=[1,2,3,4,5,6,7,8,9,10]
        lt_map=list( map(lambda x:x*2,lt) ) 
        lt_dict=dict( map(lambda x:(x,x*2),lt) )
        print('Map',lt_map)   #! [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]
        print('Dict',lt_dict) #! 1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18, 10: 20}

        #^ Filter on List
        lt_filter=list( filter(lambda x:x%2==0,lt) )
        print('Filter',lt_filter)

        #^ Filter on Dict
        data = {'Nitesh': 78, 'Rahul': 98, 'Raj': 91, 'Amar': 94, 'Abhi': 45}
        topper_name_num = dict(filter(lambda item: item[1] > 90, data.items()))
        print(topper_name_num)

        #^ Reduce
        lt_add=reduce(lambda x,y:x+y,lt)
        lt_max = reduce(lambda x, y: x if x > y else y, lt)
        print('Add Reduce',lt_add)
        print('Max Reduce',lt_max)

    except Exception as e:
        print(f"Error {e}")

    else:
        print("Code Run Successfully")



