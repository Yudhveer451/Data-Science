#4/2/26
#revise
#5/2/26
#revise

email=input("enter an email : ")
set_1=set()
if email.find("@gmail.com")=="gmail.com":
    set_1=email
    print(set_1)
else:
    print("This email is not google.com")


password=(input("enter the password : "))
if password.isdigit()==True and len(password)==8:
    print(password)
else :
    print("Enter the valid password")