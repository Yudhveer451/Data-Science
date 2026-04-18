#17/2/2026
#static or class method
#instance method accesed by object 

#class_method which is accessed by class,use when we change the class variable 
class Student1:
    school_name="ABC school"      #class variable
    def __init__(self,name,class_):
        self.name=name
        self.class_=class_
     
    @classmethod
    def change_name(cls,new_name):
        cls.school_name=new_name
        print(f"New name {new_name}")
        
    @classmethod
    def show_name(cls):
        print(f"School name {cls.school_name}")
        
        
s2=Student1("nikhil",5)
Student1.show_name()
Student1.change_name("xyz school")
Student1.show_name()
print(s2.name)


#static method - indepenent helper function 
class Password:
    def __init__(self,password):
        self.password=password
        
    @staticmethod
    def pass_is_valid(pass_1):
        return pass_1.isalpha() and len(pass_1)==8
    
    def pass_check(self):
        if self.password==pass_1:
            print("login sucessfull ")
        else:
            print("password is not correct")

pass_1=input("Enter the password : ")   

c1=Password("qwertyui")         
if not Password.pass_is_valid(pass_1):
    print("enter the valid formet ")
    
elif Password.pass_is_valid(pass_1):
    c1.pass_check()



#dunder method / magic method due to double underscore ,call itself autometically when object is created 
#__init__,__str__,etc..
class Student:
    def __init__(self,name,class_):
        self.name=name
        self.class_=class_
        
    def __str__(self):
        return f"Student name is {self.name} and class is {self.class_}"
    
s1=Student("rahul",4)
print(s1)