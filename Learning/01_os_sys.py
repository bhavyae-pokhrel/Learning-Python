import os
import shutil   
import sys        # sys.path.append && sys.exit(0) && sys.argv
import subprocess # subprocess.run

# ^ run one script from another script(.bat---->schdular.py------>main.py)
#*os.system(r'cmd /c python F:\Learning\Python\Packages\sys_module.py')
#!cmd /c → runs the command and then closes.
#! quick but block the current script till not complete (you can use in schedular file)

#*subprocess.run(["python", r"F:\Learning\Python\Packages\sys_module.py"])
#! modern & recommended(use in main script)
#! pass arguments then access using sys.args && mention python version


if __name__=="__main__":
    try:
        # ^ Get current working directory
        print("Current dir:", os.getcwd()) # F:\Learning\Python\Packages

        # ^ Join paths
        new_dir=os.path.join(os.getcwd(), "OS_Sample_Data")

        # ^ Change directory (into OS_Sample_Data folder)
        # os.chdir("F:\\Learning\\Python\\Packages\\OS_Sample_Data")
        os.chdir(new_dir)
        print("Changed dir:", os.getcwd()) # F:\Learning\Python\Packages\OS_Sample_Data
       
        # ^  List of all files && folders
        print("Contents:", os.listdir(os.getcwd())) #!['Assignment 1', 'Basic', 'Basic-II', 'DemoFolder', 'Dictionary.py', 'Downloads', 'first.py', 'os.py', 'PyMongo.py', 'PyMongoTest.py', 'PySql.py']

        # ^  Check path exists && Make single folder(same dir only)
        if not os.path.exists("DemoFolder"):
            os.mkdir("DemoFolder")

        # ^  Make deep folder (any dir----> it create ParentFolder then inside which create SubFolder) 
        os.makedirs("ParentFolder/SubFolder",exist_ok=True) #! exist_ok=True create only not exist 

        # ^ Rename file or folder
        if os.path.exists("ParentFolder") and not os.path.exists("RenamedParent"):
            os.rename("ParentFolder", "RenamedParent") #!ParentFolder/SubFolder to RenamedParent/SubFolder(should not exist)

        # ^ Check if exists file && folder or not
        print("Exists DemoFolder?", os.path.exists("DemoFolder")) #False
        print("Exists sys.py?", os.path.exists("../sys.py"))      #True

        # ^ Check directory or not
        print("Is directory?", os.path.isdir("RenamedParent"))

        # ^ Check file or not
        print("Is file?", os.path.isfile("../sys.py"))

        # ^ Get file size (bytes)
        print("Size of hashing.py:", os.path.getsize("Dictionary.py"))

        # ^ Absolute path 
        print("Absolute path:", os.path.abspath("../sys.py")) #F:\Learning\Python\Packages\sys.py

        # ^  Directory name (parent folder)
        print("Dirname:", os.path.dirname("../sys.py"))       #F:\Learning\Python\Packages

        #& Absolute path , Directory name ,sys.path  (IM CONCEPT)
        #& You run F:\Learning\Python\Packages\OperatingSystem && want to run addtion function present in F:\Learning\Python\Packages\sys_module.py
       
        #(abspath)------>F:\Learning\Python\Packages\OperatingSystem-----dirname----->F:\Learning\Python\Packages
        BASE_DIR=os.path.dirname(os.path.abspath(__file__)) #! __file__ repersents current file path
        sys.path.append(BASE_DIR)  #* now you can import any module from PROJECT_DIR but not from BASE_DIR && current_dir not change
        import sys_module
        print("Only Addition function is called from sys_module.py using sys module && Sum: ",sys_module.addition(4,3))

        print("It will run sys_module.py file using subprocess module && Sum: ")
        subprocess.run(["python", r"F:\Learning\Python\Packages\sys_module.py", "42", "54"])

        # ^  Base name (return filename && foldername)
        print("Basename filename:", os.path.basename("F:\Learning\Python\Packages\OperatingSystem.py")) #! OperatingSystem.py
        print("Basename filepath:", os.path.basename("F:\Learning\Python\Packages")) #! Packages


        # ^  Walk directory tree
        #dirpath → the current folder path being traversed.
        #dirnames → a list of folder inside dirpath.
        #filenames → a list of files inside dirpath.


        for dirpath, folder, files in os.walk(".."):
            print("Root:", dirpath, "Dirs:", folder, "Files:", files)
            break # to print only first level otherwise it traverse  till no folder present 

        # ^ Move file
        shutil.move("../hashing.py", "hashing_copy.py")

        # ^ Copy file
        shutil.copy("hashing_copy.py", "hashing_copy2.py")

        # ^ Copy folder containing files
        shutil.copytree("Download_Info", "Download_Info_Backup")

        # ^ Remove file
        open("temp.txt", "w").close()   # create file temp.txt
        os.remove("temp.txt")           # remove file temp.txt

        # ^ Remove only empty folder && error show for folder containing files
        os.rmdir("DemoFolder")

        # ^ Remove empty foldfolder or  folder containing files
        shutil.rmtree("RenamedParent",ignore_errors=True) #! ignore error like Permission Error)
        shutil.rmtree("Download_Info_Backup",ignore_errors=True)

        # ^  Split path
        print("Split:", os.path.split("F:\\Learning\\Python\\Packages\\sys.py"))

        # ^ Split file name and extension
        print("Splitext:", os.path.splitext("hashing.py"))

    except Exception as e:
        print(f"Error as {e}")
        sys.exit()