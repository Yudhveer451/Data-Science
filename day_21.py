#16/2/26
#Multiple inheritence - In which class son inherit the properties of two class

class Mother:
    def skill(self):
        print("this is skill")
        

class Father:
    def talent(self):
        print("telnet")
        
class son (Mother,Father):
    def talent_skill(self):
         print("hlo")
         
s=son()
s.talent()
s.talent_skill()

#Multilevel - in which class C inherit from B and B is inherit from the class A 
class Grandfather:
    def skill_grand(self):
        print("Grandfather")
class Father_1(Grandfather):
    def skill_father(self):
        print("father")
class Son(Father_1):
    def skill_son(self):
        print("hello son")
        
s1=Son()
s1.skill_father()
s1.skill_grand()

#Vehical method 
class Vehical:
    def engine(self):
        print("high power")

class Car(Vehical):
    def model(self):
        print("BMW")
        
class Bike(Vehical):
    def series(self):
        print("d series")
        
C = Car()
B = Bike()
C.engine()
B.series()
        
        
#Abstract method 
#blue print for other class
from abc import ABC, abstractmethod

# Abstract class
class Shape(ABC):
    @abstractmethod    
    def area(self):    #abstaract class cannot callable
        pass

    @abstractmethod
    def perimeter(self):
        pass
    
    def show():     #concrete method which is callable
        print("")

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

rect = Rectangle(5, 3)  
print("Area:", rect.area())  
print("Perimeter:", rect.perimeter())  


# Example
from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def deposite(self):
        pass
    
    @abstractmethod
    def widraw(self):
        pass
    
    
class Account(Payment):
    def __init__(self,balance):
        self.balance=balance
        
    def deposite(self):
        amount=int(input("Enter the amount : "))
        self.balance=self.balance+amount
        print(f"Amount {amount} credit succesfully ")
       
    def widraw(self,):
        amount_=int(input("Enter the amount : "))
        if self.balance<amount_:
            print("you have insufficient balance ")
        else:
            self.balance=self.balance-amount_
            print("amount withdraw succesfully ")

A1 = Account(10000)
A1.deposite()
A1.widraw()
A1.widraw()


# polymorphism - same name work different
# python can not support polymorphism 
from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def pay(self):
        pass
    
class CreditCardPayment(Payment):
    def pay(self,amount):
        print(f"Amount credit {amount} via CreditCardPayment")
        
class UpiPayment(Payment):
    def pay(self,amount):
        print(f"Amount credit {amount} via UpiPayment")

class PayPalPayment(Payment):
    def pay(self,amount):
        print(f"Amount credit {amount} via PayPal")
        
payments={CreditCardPayment(),}
        
        
class Student():
    def __init__(self,name,class_):
        self.name=name
        self.class_=class_
     
    @property   
    def show_class(self):
        print(f"{self.name} class is : {self.class_} ")  
    
    @show_class.setter    
    def show_class(self):
            new_class=int(input("Enter the class : "))
            if self.class_==new_class:
                print(f"{self.name} class is {self.class_}")
            else :
                self.class_=new_class
                print(f"{self.name} class is {self.class_}")
                
s1=Student("Rahul",4)
s1.show_class()
s1.update_class()
s1.show_class()

#GETTER - use to get the value 
@property
def class_info():
    print()
#SETTER - use to set the value
@class_info.setter
def class_info(self,n):
    print(n)

   
class Student1():
    def __init__(self,name,class_):
        self.name=name
        self.class_=class_
     
    @property
    def show_class(self):
        print(f"{self.name} class is : {self.class_} ")
        
    @show_class.setter
    def show_class(self,x):
        self.class_=x
        
        
s2=Student1("nikhil",5)
s2.show_class
s2.show_class=7
s2.show_class


#question 
dict_1 ={"ram":[5,36,3],
         "rahul":[45,34,2],
         "ankit":[3,2,5],
         "nitin":[4,6,7]}

# dict_2={(i.sort(),j.sort()) for i,j in dict_1.items()}
# print(dict_2)
l1=[]
l2=[]
for i,j in dict_1.items():
    l1.append(i)
    l2.append(sum(j))
    

    
 



