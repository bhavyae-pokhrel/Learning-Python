import  os
if __name__=="__main__":
    try:
        filename=input("Enter the filename:")
        os.remove(filename) #! Error if file does not exist

    except Exception as e:
        print(f"Error in deleting file {e}")

    else:
        print("File remove Successfully")