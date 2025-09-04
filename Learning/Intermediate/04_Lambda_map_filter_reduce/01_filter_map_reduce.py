#^ Filter

data=[21,22,35,34,64,75,76.86]
def even_num(num):
    if num%2==0:
        return True
    else:
        return False

filter_list=list(filter(even_num,data)) #! [22, 34, 64]
print(filter_list)


data = {'Nitesh': 78, 'Rahul': 98, 'Raj': 91, 'Amar': 94, 'Abhi': 45}
def topper(item):
    name, marks = item
    return marks > 90 

#^ IMPORTANT
topper_name_num = dict(filter(topper, data.items())) #! data.items() returns (key, value)
print(topper_name_num) #! {'Rahul': 98, 'Raj': 91, 'Amar': 94}




#^ Map
names=['Raj','Yash','Yashraj']
def find_length(name):
        return len(name)


len_list=list(map(find_length,names))
print(len_list) #! [3, 4, 7]

#^ IMPORTANT CONCEPT
lengths = list(map(find_length, names))  
name_len_dict = dict(zip(names, lengths))  
print(name_len_dict) #! {'Raj': 3, 'Yash': 4, 'Yashraj': 7}

name_len_dict = {name: len(name) for name in names} 
print(name_len_dict) #! {'Raj': 3, 'Yash': 4, 'Yashraj': 7}


def double(num):
    return num*2

lt=[1,2,3,4,5,6,7,8,9,10]
lt_map=list(map(double,lt)) 
print('Map',lt_map)   #! [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]

lt_dict=dict(zip(lt,lt_map))
print('Dict',lt_dict) #! 1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18, 10: 20}



#^ Reduce
import functools
nums=[5,3,6,8,4,2]
def maxi(a,b):
    if a>b:
        return a
    else:
        return b

def add(a,b):
    return a+b

print('Add using Reduce',functools.reduce(add,nums))
print('Maximum using Reduce',functools.reduce(maxi,nums))