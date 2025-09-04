my_dict = {
    'apple': 1,
    'date': 498,
    'orange': 1313,
    'papaya': 14,
    'quince': 15,
    'ugli fruit': 19,
    'watermelon': 20,
    'banana': 209,
    'cherry': 3,
    'elderberry': 5,
    'fig': 6,
    'grape': 7,
    'honeydew': 238,
    'kiwi': 9,
    'lemon': 10321,
    'mango': 11,
    'nectarine': 12,
    'raspberry': 16,
    'strawberry': 17,
    'tangerine': 18,
}


#                                #^ 1. SORT THE DICTIONARY KEYS ONLY

sort_keys=sorted(my_dict)
print(sort_keys) #!['apple', 'banana', 'cherry', 'date', 'elderberry'...]

#                               #^ 2. SORT THE DICTIONARY VALUES ONLY

sort_values=sorted(my_dict.values())
print(sort_values) #! [1,2,3,4,5,6....]




#                               #^  3. SORT THE DICTIONARY(w.r.t KEYS)

sort_dict_keys=sorted(my_dict.items())
print('SORT THE DICTIONARY(w.r.t KEYS)',sort_dict_keys)  #! [('apple', 1), ('banana', 209), ('cherry', 3)...]


#                                 #^ 4. REVERSE THE DICTIONARY(w.r.t KEYS)
reverse_dict_keys=sorted(my_dict.items(),reverse=True)
print('REVERSE THE DICTIONARY(w.r.t KEYS)',reverse_dict_keys) #![('watermelon', 20), ('ugli fruit', 19), ('tangerine', 18) ....]


#                           #^ 5. SORT THE DICTIONARY (w.r.t VALUES)
sort_dict_values=sorted(my_dict.items(),key=lambda items:items[1])
print('SORT THE DICTIONARY (w.r.t VALUES)',sort_dict_values) #! [('apple', 1), ('cherry', 3), ('elderberry', 5)...]


#                            #^ 6. REVERSE THE DICTIONARY (w.r.t VALUES)
reverse_dict_values=sorted(my_dict.items(),key=lambda items:items[1],reverse=True)
print(' REVERSE THE DICTIONARY (w.r.t VALUES)',reverse_dict_values) #![('lemon', 10321), ('orange', 1313), ('date', 498)....]



#                                   #^ CREATE DICTIONARY USING LIST OF TUPLE
tuples = [('a', 1), ('b', 2), ('c', 3)]
dict1 = dict(tuples)
print('dict from tuple',dict1) #! {'a': 1, 'b': 2, 'c': 3}

if len(dict1)==0:
    print("dict1 is empty")

else:
    print("dict1 is not empty")







#                        #^ PRINT NESTED DICTIONARY VALUE

# CASEA
student = {
    'name': 'Emma',
    'courses': {
        'math': 'A',
        'science': 'B',
        'history': 'A'
    }
}
print(student['courses']['science'])
for key, value in student.items():
    if isinstance(value, dict):   #! check if value is another dict
        print(f"{key}:")
        for sub_key, sub_value in value.items():
            print(f"   {sub_key}: {sub_value}")
    else:
        print(f"{key}: {value}")


# CASEB
nested_dict = {
    "person1": {
        "name": "Alice",
        "age": 25,
        "location": "New York"
    },
    "person2": {
        "name": "Bob",
        "age": 30,
        "location": "California"
    },
    "person3": {
        "name": "Charlie",
        "age": 35,
        "location": "Texas"
    }
}
for person,details in nested_dict.items():
    for key,value in details.items():
        print(key,value)



# CASE C:
data = [
    {"name": "Alice", "age": 25, "location": "New York"},
    {"name": "Bob", "age": 30, "location": "California"},
    {"name": "Charlie", "age": 35, "location": "Texas"}
]

for person in data:
    for key, value in person.items():
        print(key, value)





#                      #^ MAX/MIN DICTIONARY(KEY-VALUE)

sales = {'item1': 100, 'item2': 200, 'item3': 150}
print('max',max(sales.values()),max(sales,key=sales.get)) #! 200 item2
print(min(sales.values()),min(sales,key=sales.get))       #! 100 item1
print(sum(sales.values()))                                #! 450


#                                  #^ MERGE THE 2 DICTIONARY
dict1 = {'name': 'John', 'age': 28}
dict2 = {'city': 'Chicago', 'job': 'Engineer'}

dict1.update(dict2)
print(dict1)

merged_dict = dict1 | dict2
print(merged_dict)

dict3={}
for x in dict1:
    dict3[x]=dict1[x]

for x in dict2:
    dict3[x]=dict2[x]

print(dict3)


#                                   #^ Dictionary Comprehension:
sq_dict={1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
[print(x,sq_dict[x]) for x in sq_dict]




#                               #^ DEFAULT VALUE FOR MISSING KEY
my_dict = {'apple': 3, 'banana': 5,'orange':9}
my_dict.get('orange',0) #! Value of orange is 0 if orange is not present in my_dict
print(my_dict)


#                                #^ Check Key Existence Using get() Method
my_dict = {'apple': 3, 'banana': 5}
value = my_dict.get('orange')

if value is None:
    print("Key 'orange' does not exist.")
else:
    print(f"Key 'orange' exists with value: {value}")


#                                #^ Count Frequency in List && Create Dict
fruits = ['apple', 'banana', 'orange', 'apple', 'banana', 'apple']
dict_count={}

for x in fruits:
    if x not in dict_count:
        dict_count[x]=fruits.count(x)





