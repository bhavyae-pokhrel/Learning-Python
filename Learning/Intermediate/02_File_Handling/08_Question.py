from traceback import print_tb

#1. PRINT EACH ROW WITH ROW NUMBER
if __name__=="__main__":
    try:
        with open("demofile3.txt") as f:
            row_no=1
            for row in f:
                print(row_no,row)
                row_no+=1

    except Exception as e:
        print(f"Error {e}")

    else:
        print("Code Run Successfully")



#2. WORD EXIST or NOT
if __name__=="__main__":
    try:
        with open("demofile.txt") as f:
            data=f.read()
            word=input("Enter the word to find")

            if word in data:               #data.find(word)!=-1:
                print(f"{word} is Found")

            else:
                print(f"{word} is NotFound")

    except Exception as e:
        print(f"Error while reading data {e}")

#3. REPLACE THE WORD
if __name__=="__main__":
    filename = input("Enter the filename ")
    try:
        with open(filename) as f:
            data=f.read()
            new_data=data.replace("Java","Python")
            print(new_data)

            try:
                with open(filename,"w") as f:
                    f.write(new_data)
            except Exception as e:
                print(f"Error while writing file {e}")
            else:
                print("Code run Successfully")

    except Exception as e:
        print(f"Error while reading file {e}")



# 4. Find Line in which WORD occure first time
if __name__=="__main__":
    try:
        word=input("Enter the word to search ")
        line=1
        with open("demofile.txt") as f:
            data=f.readline()

            while data:
                if word in data:
                    print(line)
                    break

                else:
                    line+=1
                    data=f.readline()
            else:
                print(f"{word} not Found")

    except Exception as e:
     print(f"Error while reading file")

    else:
        print("Code Run Successfully")

#5. FIND THE NUMBER OF EVEN NUMBER
if __name__=="__main__":
    try:
        with open("demofile.txt") as f:
            data=f.read()
            count=0

            nums=data.split(",") # return list
            for i in nums:
                i = i.strip()
                if i.isdigit():  # Check if it's a non-empty number
                     if int(i) % 2 == 0:
                        count += 1
        print(count)
    except Exception as e:
        print(f"Error while open file {e}")








