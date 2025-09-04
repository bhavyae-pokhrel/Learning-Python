class Student:
    class_attribute_name = "Bhavyae"

    def __init__(self, stu_name, stu_grade):
        self.stu_name = stu_name
        self.stu_grade = stu_grade
        print(f"Student {self.stu_name} Constructor Called with grade: {self.stu_grade}")

    
    def print(self):                                               #^ how to access class attribute in normal method
        print(f"Object Attribute: {self.stu_name,self.stu_grade}, Class Attribute {Student.class_attribute_name}")


    @staticmethod
    def start():
        print("Static Method which doesn't need self")    

    @classmethod
    def modify_classAttribute(cls, new_name):
        cls.class_attribute_name = new_name  #! modify class attribute

    @classmethod
    def print_classAttribute(cls):
        print("Class Method which print/modify only class attribute")
        print(f"Class Attribute: {cls.class_attribute_name}")     #! print class attribute

    def __del__(self):
        print(f"Student object with name {self.stu_name} and grade {self.stu_grade} is being deleted.")


if __name__ == "__main__":
    try:
        #^ Student can access only @staticmethod ,@classmethod && class_attribute
        #^  s1 can access everything
        s1 = Student('Hari', 89.5)

        Student.start(), s1.start()
        s1.print()  #!Student.print() Wrong  print() is an instance method.
        Student.print_classAttribute(), s1.print_classAttribute() 

        Student.modify_classAttribute("Raj"), Student.print_classAttribute()
        s1.modify_classAttribute("Aman"), s1.print_classAttribute()


        print(s1.stu_name,s1.stu_grade)  #!Student.stu_name && Student.stu_grade WRONG

        print(Student.class_attribute_name, s1.class_attribute_name)   
  
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
    else:
        print("Code Executed Successfully")

    finally:
        del s1 #! call __del__ True or False
        print("End of Code")




