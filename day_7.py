#marks= int(input("enter the markes"))

'''if marks>=50:
    print("pass")
    if marks >=60:
        print("Grade c")
    if marks >=70:
         print("Grade B")
    if marks >=80:
        print("Grade A")
    if marks >=90:
         print("Grade A+")
else : 
    print("fail")      '''
    
    
'''if marks>=50 & marks<=60:
    print("pass")
    if marks >=60 & marks <=70 : 
        print'''
        
'''age = int(input("enter the age : "))
ticket = bool(input("enter the bool value  :"))
if age >=18 and ticket == True:
    print("enter in the party ")
    if age>=60:
        print("get the discount ")
elif age<18 :
    print("it is child")
    
else : 
    print("person has no ticket : ")'''
    
'''value = int(input(1 for add
                   2 for subtrction 
                   3 for divide 
                   4 for multiply ))
a=int(input("enter the value a : "))
b=int(input("enter the value of b :"))

match value :
    case 1:
        print("add",a+b)
    case 2:
        print("sub",a-b)
    case 3 :
        print("divide",a/b)
    case 4 : 
        print("multiply",a*b)
    case _ : 
        print("enter the valid input") '''
        
'''a,b=2,3
if a:
    print("hello")
else : 
    print("add",a+b)
    
if  "" : 
    print("hello")
else :
    print("add",a+b)
    
l1 = [] # if take  as an empty it take it false 
if l1 :
    print("hello")
else : 
    print("dd")
    '''
   
'''n= 4
for i in range(1,n+1) :
    for j in range(1,n+1):
        if j<=i:
            print("*",end ="")
        else:
            print("",end="")
    print()
print("-----------") 
m=3
n=5   
for i in range (1,m+1):
    for j in range (1,n+1):
        if j>=i+1 and j<5-i:
            print("*", end="")
        else :
            print("",end="")
    print()'''
    
n=4
for i in range(0,n):
    for j in range(0,n):
        print("*",end="")
    print()

n=4            
for i in range(0,n):
    for j in range(0,n):
        if j<=i:
            print("*",end="")
        else:
            print("",end="")
    print()
    
'''for i in range(0,3):
    for j in range(0,5):
        if j>i+1 and j<5-i:
            print("*",end="")
        else:
            print("",end="")
    print()'''
        
for i in range(0,n):
    for j in range(0,i+1):
        print("*",end="")
    print()
  
n=4  
for i in range(0,n):
    for j in range(0,i):
        print(" ",end="")
    for j in range(0,n-i):
        print(i+1,end="")
    print()
    
n = 5
for i in range(n):
   for j in range(0, n - i):
       print(" ", end="")
   for k in range(1, i*2):
       print("*", end="")
   print()
   
