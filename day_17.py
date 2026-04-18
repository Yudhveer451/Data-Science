#10/2/2026
#Functions 

#Hidher order function -> function as a argument or return a function
def function_1(fun_1,a,b):
    return fun_1(a,b)

def add(a,b):
    return  a+b

print(function_1(add,7,8))


#Decorator---------------------------------------------
#add the functionality without any chage in the original function
def my_decorator(func):
    def wrapper():
        print("function start - ")
        func()
        print("function end -")
    return wrapper

@my_decorator
def my_func():
    print("this is a function")

my_func()

import time
def my_decorator_1(func):
    def wrapper(*args,**kwargs):
        Start=time.time()
        print("function start - ")
        result=func(*args,**kwargs)
        return f"{result} time taken {time.time()-Start}"
    return wrapper

@my_decorator_1
def multiply_num(x,y):
    return x*y

print(multiply_num(7,8))

list_1 = [[1,2,3],[4,5,6],[7,8,9]]
# transpose = [[list_1[j][i] for j in range(len(list_1))] for i in range(len(list_1[0]))]
# print(transpose)

list_2=[[0,0,0],[0,0,0],[0,0,0]]
for i in range(len(list_1)):
    for j in range(len(list_1[0])):
        list_2[i][j]=list_1[j][i]
print(list_2)