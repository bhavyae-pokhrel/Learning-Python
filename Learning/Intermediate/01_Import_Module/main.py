
#^ If import file is at different folder
#! import sys 
#! sys.path.append(r"C:\path\to\your\folder") 


import module
if __name__=="__main__":
    try:
        val=module.num
        module.greet(val)
    
    except Exception as e:
        print(f"Error is {e}")