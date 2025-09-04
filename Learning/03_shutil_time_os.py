import shutil
import os
from datetime import datetime,timedelta
import time

def get_percentage(location):
        try:
            if not os.path.exists(location):
               print(f"path does not exist: {location}")
              
            usage = shutil.disk_usage(location)               #!fetch disk usage
            time.sleep(10)
           
            total_space = round(usage.total / (1024 ** 3), 2) #!usgae.total total space
            used_space = round(usage.used / (1024 ** 3), 2)   #!usgae.used  used space
            free_space = round(usage.free / (1024 ** 3), 2)   #!usgae.free  free space
            percent_used = round((usage.used / usage.total) * 100) 

            return total_space, used_space, free_space, percent_used
        
        except Exception as e:
            print(f"Error in get_percentage {e}")

def creation_modification_time(file_path):
    if os.path.exists(file_path):
    
        creation_time = os.path.getctime(file_path)        #! Creation time
        modification_time = os.path.getmtime(file_path)    #! Last modification time

        print(creation_time,modification_time) #1575709424.4609778 1756415039.325424

        #! time.ctime=human readable time
        readable_creation_time = time.ctime(creation_time)        #! Creation Time: Sat Dec  7 14:33:44 2019
        readable_modification_time = time.ctime(modification_time)#! Modify Time: Fri Aug 29 02:33:59 2025

        print(f"Creation Time: {readable_creation_time}")
        print(f"Modification Time: {readable_modification_time}")
    else:
        print(f"File does not exist: {file_path}")

if __name__=="__main__":
    try:
        HourDateTime = datetime.today()                 # 2025-08-31 07:21:42.741367
        cutoff_date = datetime.now() - timedelta(days=5)# 2025-08-26 22:09:46.217205
        packageName=HourDateTime.strftime("%Y%m%d%H%M") # 202508310721 #! use in script
        fodlerName=HourDateTime.strftime("%Y%m%d")      # 20250831     #! use in script


        creation_modification_time("C:")
        total_space, used_space, free_space, percent_used=get_percentage("C:") 
        print(total_space, used_space, free_space, percent_used)

        # src=os.path.join(os.getcwd(),"lib_logger")
        # dest=os.path.join(os.getcwd(),"lib_logger1")
        # shutil.copy(src,dest)
        # shutil.copytree(src,dest)
        # shutil.move(src,dest)
        # os.remove(dest)
        # shutil.rmtree(src,ignore_errors=True) #! ignore error like Permission Error

        
    except Exception as e:
        print("Error in shutil_process")
         