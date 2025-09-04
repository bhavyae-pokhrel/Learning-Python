import sys
# print(sys.version)
# print(sys.platform)
# print(sys.getsizeof(__file__))
# sys.modules
# sys.exit()
# sys.append()
# sys.args[1]

#! this function execute by os using sys.path.append && run in cmd (python sys_module.py 23 54)as well
   
def addition(x,y):
    print(x+y)

if __name__=="__main__":
    try:
        a=int(sys.argv[1])
        b=int(sys.argv[2])
        ans=addition(a,b)


       
    except Exception as e:
        print(f"Error as {e}")