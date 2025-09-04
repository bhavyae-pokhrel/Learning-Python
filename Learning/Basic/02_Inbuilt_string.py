
def main():  #! strings are immutable---->no string method directly changes the original string.
    try:
        name="Bhavyae" 
        intro= f"My Myself, \n {name}" 
        print(intro)
        # My Myself, 
        #  Bhavyae

        #^ Splits string by new lines.
        print(intro.splitlines()) #! ['My Myself, ', ' Bhavyae'] 

        #^ Important Inbuilt Function
        x="heLLo world"
        print(x[4])
        print(len(x))
        print(x.replace('L','l'))
        print(x.find('o'),x.rfind("o"))  #! first occurance and last occurance
        print(x.count('L')) #2
        [print(i) for i in x if i=='L']     # L \n L

        #^ Slice [start:end:step)
        print(x[0:4],x[:4])   
        print(x[2:])  
        print('same',x[:],x) # heLLo world heLLo world
        print('reverse',x[::-1])        #! reverse string 

        
        #^ String -->List
        string=x.split()       #x.split('l') ['heLLo wor', 'd']
        list=' '.join(string)  #!'' is a separator
        print('list->',list)   #heLLo world

        #^ List--->String
        string = ''.join(list)
        print('string ',string)#heLLo world

        #^ Others
        print(x.startswith('He'))# False
        print(x.endswith('ld')) # True
        print(x.capitalize())
        print(x.lower())
        print(x.upper())
        print(x.title())       # capital each word in string
        print(x.strip())       # remove starting and ending space " hello  "-->"hello"


       

    except Exception as e:
        print(f"An unexpected error occurred: {e}")

    finally:
        print("Execution Finished")

if __name__ == "__main__":
    main()
