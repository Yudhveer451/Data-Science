#13/2/2026
#class is blue print and object is entity
#inheritence - it inherit the property of its parent class
class BANK:
    bank_name="SBI"
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance
        self.__balance=balance
       
    def show_details(self):
      return f"{self.name},{self.balance}"

s1=BANK("mandeep",10000)
print(s1.name)
print(s1.balance)

#abstraction
#inheritance

class Dada:
    def __init__(self,name,age):
         self.name=name
         self.age=age
    def showdetail(self):
        return f"{self.name},{self.age}"
    

class papa(Dada):
       def __init__(self,father_name,father_age,name,age,school_name):
         super().__init__(self,name,age)  
        #  self.father_name=father_name
        #  self.father_age=father_age
         self.name=name
         self.age=age
         self.school_name=school_name

         
    
         def showdetails(self):
           super.showdetails()  
        #  self.father_name=father_name
        #  self.father_age=father_age    
         return f"{father_name},{father_age}"


s=papa("mandeep",56,"gaggu",20,"mimit")    
s.showdetail()


class Banking():
    def __init__(self,name,pin_1,balance):
        self.name=name
        self.pin_1=pin_1
        self.balance=balance
        self.update_pin()
        
    def menu(self):
        self.take_data()
        
    def exit(self):
        print("thanks for visiting")
        
    def pin(self):
        pin=int(input("enter the pin 4 digit "))
        MAX_VALUE=4
        if pin==self.pin_1:
            return True
        else:
            return False
        
    def generate_pin(self):
        pin=int(input("Enter pin : "))
        self.pin_1=pin
        self.take_data()
        
    def update_pin(self):
        data=int(input(f"""You have pin Press 1 for continue :
                        Genrate pin Press 2 :
                       """))
        match data:
            case 1:
                self.take_data()
            case 2:
                self.generate_pin()
            case _:
                print("Please enter the valid data")
                
        
        
    def take_data(self):
        value = int(input(f'''    Hlo, {self.name} please enter the detail
    Press 1 for Deposite 
    Press 2 for withdraw
    Press 3 for Check balance
    Press 4 for Exit
    '''))

        match value :
            case 1:
                self.deposit()
            case 2:
                self.widraw()
            case 3 :
                self.check_balance()
            case 4:
                self.exit()
            case _ : 
                print("enter the valid Data")
                
    def deposit(self):
        #amount=int(input("enter the amount :"))
        if self.pin():
            amount=int(input("enter the amount :"))
            print(f"amount is deposit successfuly {amount}")
            self.balance=self.balance+amount
            self.menu()
        else :
            print("enter the valid pin ")
                    
    def widraw(self):
        # amount_2=int(input("enter the amount :"))
        if self.pin():
            amount_2=int(input("enter the amount :"))
            if amount_2>self.balance:
                print("you have insufficient balance ")
            else:
                self.balance=self.balance-amount_2
                print(f"amount withdraw succesfully {self.balance} ")
                self.menu()
        else:
            print("enter the valid pin ")
        
    def check_balance(self):
        if self.pin():
            print(f"amount fetched succesfully {self.balance}")
            self.menu()
        else:
            print("invalid pin")
            
b1=Banking("yudheer",1234,200)