#19/2/2026
#Error hendling

# try:
#     age=int(input("Enter the age : "))
#     print("age",age)
# except ValueError:
#     print("Please enter the age in number")

# age=int(input("Enter the age : "))
# print("age",age)

# balance=5000
# try:
#     amount=int(input("Enter the withdraw amount: "))
#     if balance<amount:
#         raise Exception("Insuffuceient balance ")
#     print("Transaction successfully")
    
# except ValueError:
#     print("Please enter the number ")
    
# except Exception as e:
#     print("Transaction failed :",e)
    
# finally:
#     print("code run suceesfully")
    
    
# #Custoom error - create youe own error
# class InsufficientBalanceError(Exception):
#     pass

# balance=5000
# try:
#     withdraw=int(input("Enter the amount: "))
#     if withdraw>balance:
#         raise InsufficientBalanceError("you cannot withdraw more then your balance ")
    
#     balance-=withdraw
#     print("Transaction succesfully :")
#     print("Amount wihdraw succesful",withdraw)
    
# except InsufficientBalanceError as e:
#     print("Transaction faild :",e)
    
    
#Question
list_1=[1,[2,[3,4],5],6]
def cal_num(t):
    l2=[]
    for i in t:
        if isinstance(i,list):
            l2.extend(cal_num(i))
        else:
            l2.append(i)
       
    return l2
print(cal_num(list_1))
