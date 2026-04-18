#12/2/2026
#oops - object oriented programming
#use real world identity through classs and object
#class --> blue print
#object -->real world identity
class Student:
    pass
s=Student()

class Student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
        self.show_user()
    def show_user(x):
        print(f"My name is {x.name} age is {x.age}")
        
s1=Student("Yudhveer",22)
s1.show_user()
# s1.show_user()
# print(s1.name)
# print(s1.age)

# class Cube:
#     def __init__(self,side):
#         self.side=side
#     def area(self):
#         print(f"area of cube is {self.side*self.side}")
# c1=Cube(3)
# c1.area()

class Circle:
    def __init__(self,r,pi):
        self.r=r
        self.pi=pi
    def area(self):
        print(f"area of circle is {self.pi*(self.r**2)}")
        
c2=Circle(13,3.14)
c2.area()

#banking app for withdraw and deposit the cash 
class Banking():
    def __init__(self,name,pin_1,balance):
        self.name=name
        self.pin_1=pin_1
        self.balance=balance
        
    def pin(self):
        pin=int(input("enter the pin 4 digit "))
        if pin==self.pin_1:
            return True
        else:
            return False
               
    def deposit(self,amount):
        if self.pin():
            print(f"amount is deposit successfuly {amount}")
            self.balance=self.balance+amount
        else :
            print("enter the valid pin ")
        
        
    def widraw(self ,amount_2):
        if self.pin():
            if amount_2>self.balance:
                print("you have insufficient balance ")
            else:
                self.balance=self.balance-amount_2
                print(f"amount withdraw succesfully {self.balance} ")
        else:
            print("enter the valid pin ")
        
    def check_balance(self):
        if self.pin():
            print(f"amount fetched succesfully {self.balance}")
        else:
            print("invalid pin")

b1=Banking("Yudhveer",1234,4000)
b1.deposit(20000)
b1.check_balance()
b1.widraw(500000)
b1.widraw(5500)