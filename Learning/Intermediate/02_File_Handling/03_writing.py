# overwrite data whole data
if __name__ == "__main__":
    try:
        filename = input("Enter the filename: ")
        content = input("Enter the content: ")
        with open(filename, "w") as f: #! create if not exist otherwise overwrite the whole content
            try:
                f.write(content)
            except Exception as e:
                print(f"Error while writing in file: {e}")

            else:
                print("Code Run Successfully")

    except Exception as e:
        print(f"Error while opening the file: {e}")







# if __name__ == "__main__":
#     try:
#
#         with open("demofile2.txt", "w") as f:
#            for x in range(1,11):
#                 try:
#                     f.write(str(x)+" ")
#                 except Exception as e:
#                     print(f"Error while writing in file: {e}")
#
#     except Exception as e:
#         print(f"Error while opening the file: {e}")
#
#     else:
#         print("Code run successfully")