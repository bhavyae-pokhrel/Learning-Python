#^ All Not Mutable list Method applicable on Tuple
#^ slicing[start:end),+ (concatenate), * (multiply), sorted(lst), reversed(lst), count(x), sum(lst), max(lst), min(lst)
#^ NOTE--> a=(2) WRONG  a=(2,) CORRECT


def main():
    try:
        tuple_example = (1, 2, 3, 4)
        #list_from_tuple = list(tuple_example) #! convert tuple--->list
        [print (x ,end=" ") for x in tuple_example] 
        [print(x, end=" ") for x in tuple_example if x%2==0]
        [print("even") if x%2==0 else print("Odd")  for x in tuple_example]


        thistuple = ("apple", "banana", "cherry","orange","kiwi","mango")
        print(thistuple[4:-1]) #('kiwi',)

        lt=[x for x in thistuple if "a" in x]   #! return list
        combain_tuple=thistuple+tuple(lt)       #! merge list && tuple

        print(combain_tuple)
        print(combain_tuple.count("apple"))
        print(combain_tuple.index("apple")) 

        int_tuple=(23,45,4324,6452,1423)
        print(min(int_tuple))
        print(max(int_tuple))
        print(sum(int_tuple))

        #^ sorted-->return list && reversed---->return iterator
        print(sorted(int_tuple))  #[23, 45, 1423, 4324, 6452]
        reversed_tuple = tuple(reversed(thistuple)) #('mango', 'kiwi', 'orange', 'cherry', 'banana', 'apple')
        print(reversed_tuple)

    except Exception as e:
        print(f"Exception Error: {e} - An unexpected error occurred.")

    else:
        print("Code Executed Successfully")

    finally:
        print("End of Code")


if __name__=="__main__":
    main()