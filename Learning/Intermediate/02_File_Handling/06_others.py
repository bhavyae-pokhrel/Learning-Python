# r+(READ_WRITE)(overwriting from the starting of file)----------------------->  no truncate
# w+(WRITE_READ)(remove whole previous data && pointer reach to end)-----------> truncate
# a+ (APPEND AND READ) (adding data from end && pointer reach to end)----------> no truncate

# CONTENT IN FILE             ADD DATA            UPDATE CONTENT IN FILE
# r+ 1 2 3 4 5 6 7 8 9 10 ----HELLO WORLD------>  HELLO WORLD 7 8 9 10
# w+ 1 2 3 4 5 6 7 8 9 10 ----HELLO WORLD------>  HELLO WORLD
# a+ 1 2 3 4 5 6 7 8 9 10 --  HELLO WORLD--->     1 2 3 4 5 6 7 89 10 HELLO WORLD

if __name__=="__main__":
    try:
        filename= r'F:\Learning\final_Python\Intermediate\02_File_Handling\demofile4.txt'  #input("Enter the filename: ")
        with open(filename,"w+") as f: 
            try:
                content =  "HELLO WORLD"   #input("Enter the content: ")
                f.write(content)
                print('data->',f.read()) #! 7 8 9 10      #FOR -w+ && a+ data---> empty

            except Exception as e:
                print(f"Error in writing or reading data {e}")
            else:
                print(f"Code Run Successfully")

    except Exception as e:
        print(f"Error in reading file {e}")