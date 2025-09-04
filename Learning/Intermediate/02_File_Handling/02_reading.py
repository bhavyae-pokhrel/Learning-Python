if __name__=="__main__":
    try:
        filename = r"F:\Learning\final_Python\Intermediate\02_File_Handling\demofile3.txt" #input("Enter the filename: ").strip() 
        with open(filename) as f: #! Error if file does not exist
            try:
                data = f.read()          #^whole data in same format 
                line1 = f.readline()     #^ 1 2 3 4 5 6 7 8 9 10 first line
                data_list = f.readlines()#^ ['1 2 3 4 5 6 7 8 9 10\n', '11 12 13 14 15 16 17 18 19 20\n', '21 22 23 24 25 26 27 28 29 30\n', '31 32 33 34 35 36 37 38 39 40\n', '41 42 43 44 45 46 47 48 49 50\n', 'Hello World']
                print('data', data)
                print('line1', line1)
                print('data3', data_list)
            except Exception as e:
                print(f"Error while reading in file: {e}")
            else:
                print(f"Code Run Successfully")

    except Exception as e:
        print(f"Error while opening the file {e}")

    try:
        with open(r"F:\Learning\final_Python\Intermediate\02_File_Handling\demofile.txt") as f:
           for line in f:  #! Use Interator (consume less space)
               print(line)
               #^1 2 3 4 5 space when print new line
            
               #^6 7 8 9 10

    except Exception as e:
        print(f"Error while opening the file {e}")


    else:
        print("Code run successfully")


