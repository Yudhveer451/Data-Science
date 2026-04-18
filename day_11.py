#2/2/2026
#zip(combine the element) enimerate , reversed, sorted

#zip
list_name=['a','b','c','v','r']
marks=[10,20,30,40,50]
print(zip(list_name,marks))
l1=[keyvalue for (keyvalue) in zip(list_name,marks)]
print(l1)

#unzip
combine=zip(list_name,marks)
list_name,marks=list(zip(*combine))
print(list_name)
print(marks)

#enumerate -- indexing the list
student_name=["ravi","azad","rahul"]
for i,j in enumerate(student_name,start=3):
    print(i,j)
    
student_name=["ravi","azad","rahul"]
for i,j in enumerate(student_name,start=-1):
    print(i,j)
    
#reversed --element reverse
list_num= [4,35,6,36,3,2,57,22]
print(list(reversed(list_num)))
print(list_num)

#sorted - sort the number
list_1=[2,1,4,353,1,34,21,547,3]
print(sorted(list_1))
print(list_1)

print(sorted(list_1 ,reverse=True))
print(sorted(list_1 ,reverse=False))
print(list_1)

#question
'''num=int(input(("Enter the value : ")))
original=num
reverse=0
while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

if original == reverse:
    print("Palindrome number")
else:
    print("Not a palindrome number")'''

#print(3**3+4**3+3**3)
num= int(input("Enter the number: "))
original=num
x=0
while num > 0:
    rem= num%10
    x=x+rem**3
    num=num//10
if original == x:
    print("Armstrong number")
else:
    print("Not a armstrong number")   


#2
'''l5=[1,2,3,4,54,324,66,234,363]
j=l5[0]
for i in l5:
    if i>j:
        j=i
print(j)'''
  
#find second largest 
l5=[-3451,-2,-3,-4,-54,-324,-66,-234,-363]
large=second_large=float('-inf')

for i in l5:
    if i > large :
        second_large=large
        large=i
print("largest : ", large)
print("second largest :",second_large)



l5=[3451,2,3,4,54,324,66,234,363]
large=0
second_large=0
for i in l5:
    if i > large :
        #second_large=large
        large=i
    elif i>second_large and i!=large:
        second_large=i
print(large)        
print(second_large)        



