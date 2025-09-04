# append data from end
if __name__=="__main__":
    try:
        filename=input("Enter the filename: ")
        content=input("Enter the content: ")
        try:
            with open(filename, "a") as f:  #! create if not exist otherwise add content from backward
                f.write(content)

        except Exception as e:
            print(f"Error while opening data")

    except Exception as e:
        print(f"Exception Error {e}")

    else:
        print("Code Run Successfully")

# if __name__=="__main__":
#     try:
#         with open("demofile.txt","a") as f:
#             for x in range(1,100):
#                 f.write(str(x)+" ")
#
#     except Exception as e:
#         print(f"Error while opening data")
#
#     else:
#         print("Code Run Successfully")