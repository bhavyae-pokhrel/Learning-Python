#^ Mutates original list==> append(x), extend(iterable), insert(index, x), remove(x), pop() / pop(index), clear(), sort(), reverse()
#^ NOT mutate original list===>slicing[start:end),+ (concatenate), * (multiply), sorted(lst), reversed(lst), count(x), sum(lst), max(lst), min(lst)

if __name__=="__main__":
    try:
        numbers=['Hello',34,12,45,56,36,55,32,65,90]

        numbers[0]=23
        print('change',numbers) #[23, 34, 12, 45, 56, 36, 55, 32, 65, 90]

        #^ List Comphensive(tuple/set/dict applicable)
        [print (x ,end=" ") for x in numbers] 
        [print(x, end=" ") for x in numbers if x%2==0]
        [print("even") if x%2==0 else print("Odd")  for x in numbers]




        print(numbers.index(12))  #! work on list---->  raise error if not present 
        #print(numbers.find(12))  #! work on string---> return -1 if not found

        numbers_copy=numbers.copy() 
        #! it create object where if original change int/str... will not affect copy but list/dict.. it affect copy

        numbers.append(10)  
        print('append_numnber',numbers) #[23, 34, 12, 45, 56, 36, 55, 32, 65, 90, 10]

        #numbers.append([20,30])  
        #print('append_list',numbers) #[23, 34, 12, 45, 56, 36, 55, 32, 65, 90, 10, [20, 30]]

        numbers.extend([11, 12, 13])  #! concate 2 list
        print('extend', numbers) #[23, 34, 12, 45, 56, 36, 55, 32, 65, 90, 10, 11, 12, 13]


        list1 = ['a', 'b', 'c']
        list2 = [1, 2, 3]

        #^ Zip as list of tuples
        zipped_list = list(zip(list1, list2))
        print('zip', zipped_list)  #! [('a', 1), ('b', 2), ('c', 3)]

        #^ Create dictionary from zip
        dict1 = dict(zip(list1, list2))
        print('dict from list of tuple', dict1)  #! {'a': 1, 'b': 2, 'c': 3}

        if len(dict1)==0:
            print("dict1 is empty")

        else:
            print("dict1 is not empty")



        numbers.insert(2, 15)  #! add 15 at 2 index(specific)
        print('inserted', numbers) #[23, 34, 15, 12, 45, 56, 36, 55, 32, 65, 90, 10, 11, 12, 13]

        #^ strings_sort=sorted(strings)-->sort w.r.t aplhabet && sorted(string,key=len)-->sort w.r.t len
        #^ sorted w.r.t  last_name(details in lambda)
        def last_name(name):
            return name.split()[1]
        
        data=['Shubham Gill', 'Rohit Sharma', 'Virat Kohli', 'Suresh Raina', 'Ishan Kishan', 'Sachin Tendulkar']
        print (sorted(data),key=last_name)



        numbers_sort=sorted(numbers)
        print('sort without changing original', 'Numbers: ',numbers," ","Numbers_Sort: ",numbers_sort)
        #! [23, 34, 15, 12, 45, 56, 36, 55, 32, 65, 90, 10, 11, 12, 13]    [10, 11, 12, 12, 13, 15, 23, 32, 34, 36, 45, 55, 56, 65, 90]

        numbers.sort() 
        print('sort with changing original', numbers)

        total_sum=sum(numbers)
        print('sum',total_sum)

        max_num=max(numbers)
        print('max',max_num)

        min_num=min(numbers)
        print('min',min_num)

        count_num = numbers.count(3)
        print('count3',count_num)

        sub_numbers = numbers[2:5] #! not effect on original list
        print('sub-array',sub_numbers)

        numbers.reverse()
        print('reverse',numbers)


       # numbers.remove(9) #! ERROR if 9 is not present in list so use if else
        if 9 in numbers:
            numbers.remove(9)
        else:
            print('9 is not present in numbers')


        last=numbers.pop()    # remove last number
        print('Remove last number',last)

        specific=numbers.pop(4)   # remove 56
        print('Removed specific index',specific)

        empty=numbers.clear()
        print('empty',empty) #! None

    except Exception as e:
        print(f"Exception Error: {e} - An unexpected error occurred.")

    else:
        print("Code Executed Successfully")

    finally:
        print("End of Code")


