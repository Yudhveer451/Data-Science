#6/2/2026
#functions
#default argument

#**kwargs multiple keyword argument

def student_info(**kwargs):
    return kwargs

r= student_info(name="Nikhil",age=22,course="B.tech")
print(r)

def student_info(**kwargs):
    for i,j in kwargs.items():
        print(i,j)

r= student_info(name="Nikhil",age=22,course="B.tech")
print(r)


list=[1,2,3]
def func(a,b,c):
    return a+b+c
print(func(*list))
print(*list)


dict_1={"name":"nikhil", "age":23,"roll_no":322}

def dict_input(**x):
    # for i,j in x.items():
    #     print(i,j)
    return x
print(dict_input(**dict_1))


#name spaces -- container where values reference the object
x = 100 #"global"

def outer():
    x = 50 #"enclosing"
    def inner():
        x = 25 #"local"
        print(x)  # Local scope
    inner()
    print(x)  # Enclosing scope

outer()
print(x)  # Global scope


#closer function --A closure is a function that remembers the variables from the scope in which it was created, even if that scope is no longer active.
# A closure happens when:
# You have a nested function (a function inside another function).
# The inner function uses variables from the outer function.
# The outer function returns the inner function.
# The returned inner function keeps a reference to the variables from the outer function’s scope — this is called closing over the variables.

def multiplier(n):
    def multiply(x):
        return x*n
    return multiply

double=multiplier(2)
#print(double(5))
print(double(6))

#scope --resion a variable can acess 
x=50
def value():
    global x
    x+=12
    return x
print(value())


count = 0
def counter():
    global count
    count+=1
    return count
print(counter())
print(counter())
print(counter())
# print(counter())
# print(counter())
# print(counter())
# print(counter())
# print(counter())
# print(counter())
# print(counter())
# print(counter())
# print(counter())
# print(counter())


#non local 
def num_1():
    x=10
    def num_2():
        nonlocal x
        x+=5
        return x
    return num_2
num_3=num_1()
print(num_3())



dict_1={"name":"nikhil", "age":23,"roll_no":322}
def reverse_key(**x):
    dict_2={}
    for i,j in x.items():
        dict_2[j]=i
    return dict_2
      
    
print(reverse_key(**dict_1)) 
       
       
def sum(**a):
    for i in a.values():
        print(i)
print(sum())