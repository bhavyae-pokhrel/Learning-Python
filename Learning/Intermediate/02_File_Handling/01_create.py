if __name__ == "__main__":
    try:
        content = input("Enter the content")
        filename=input('Enter the file name')
        try:
            with open(filename, "x") as f: #! If the file already exists, it raises a FileExistsError.

                try:
                    f.write(content)
                except Exception as e:
                    print(f"Error while writing {e}")
                else:
                    print(f"Code Run Successfully")

        except Exception as e:
            print(f"Error while creating {e}")

    except Exception as e:
        print(f"Exception Error {e}")



# if __name__ == "__main__":
#     try:
#         try:
#             with open("demofile3.txt", "x") as f:
#                 for x in range (1,101):
#                     try:
#                         f.write(str(x)+" ")
#                         if x % 10 == 0 or x==10:
#                             f.write("\n")
#
#                     except Exception as e:
#                         print(f"Error while writing {e}")
#
#         except Exception as e:
#             print(f"Error while creating {e}")
#
#     except Exception as e:
#         print(f"Exception Error {e}")
#
#     else:
#         print("Code Run Successfully")





