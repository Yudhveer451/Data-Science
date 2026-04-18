#3/2/26
#Functions
def greet_name():            #for define 
    print("hello world")
greet_name()                 #for call

def greet_name_1(n):         #n parameter place holder - build the variable
    print(f"hello {n}")
greet_name_1("Yudhveer")     #pass argument--assign the value

def add_name(a,b):
    return a+b
print(add_name(4,3))

def student_data(name,age):
    '''This is the data of student'''
    return f"{name},{age}"
print(student_data(16,'Yudhveer'))           #positional argument
print(student_data(age=17,name="Yudhveer"))  #keyword argument
print(student_data(name="Yudhveer",age=16))   

#doc string - use for documentation 
def student_data(name,age):
    '''This is the data of student'''
    # student_data(__doc__)
    return f"{name},{age}"

#question
list_num=[34,2,34,255,12,6]
str_1="My name is Yudhveer sharma"
list_1=str_1.split()
j=[]
for i in list_1:
    if len(i)>len(j):
        j=i
print(j)

#by using function 
def largest_num(x):
    x=x.split()
    j=[]
    for i in x:
        if len(i)>len(j):
            j=i
    return j

print(largest_num("my name is yudveer"))


# str_2="this is data science class"
# for i in str_2:
#     print(i)

# s="10+3**2"
# print(eval(s))

'''num =12345678
new_num=str(num)
x="0"
for i in new_num:
    x=x+"+"+i
print(eval(x))'''

num=12345678
sum=0
while num>0:
    rem=num%10
    sum=sum+rem
    num=num//10
print(sum)

def sum_number(x):
    sum=0
    while x>0:
        rem=x%10
        sum= sum+rem
        x=x//10
    return sum

str_3="this is string use for find vowel"

def find_vowel(x):
    x=list(x)
    count=0
    vowel_str=["a","e","i","o","u"]
    vowel=[]
    for i in x:
        for j in vowel_str:
            if i==j:
                count+=1
    return count

print(find_vowel("this is string use for find vowel"))

def find_vowel_1(x):
    vowel="aeiouAEIOU"
    count=0
    for i in x:
        for j in vowel:
            if i==j:
                count+=1
    return count
print(find_vowel_1("this Is string use for find vowe"))



print(student_data.__doc__)