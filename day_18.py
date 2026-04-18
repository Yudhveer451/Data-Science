#11/2/26
#Recursion-->function calls itself
#use one base condition to break the recursion

#find the factorial----------------------------------
def factorial(n):
    if n==1:
        return 1
    else:
        return n*factorial(n-1)

print(factorial(5))

#fibonacci series------------------------------------
def fibonacci(x):
    if x==0:
        return 0
    elif x==1:
        return 1
    else:
       return fibonacci(x-1)+fibonacci(x-2)
for i in range(0,6):       
    print(fibonacci(i))
    
    
list_1=[[1,2,3],[3,5,3],[5,4,6]]
list_2=[[3,4,2],[5,4,2],[6,4,1]]
list_3=[[0,0,0],[0,0,0],[0,0,0]]
for i in range(len(list_1)):
    for j in range(len(list_1[0])):
        list_3[i][j]=list_1[i][j]+list_2[i][j]
print(list_3)
     
#generator ------------------------------------------
#values generate on the fly  
#yield- store the value return when we call next
def square(n):
    for i in range(n):
        yield i*i
t=square(5)
print(next(t))
print(next(t))
print(next(t))
print(next(t))
print(next(t))


list_1=[[1,2,3],
        [3,5,3],
        [5,4,6]]
list_2=[[3,4,2],
        [5,4,2],
        [6,4,1]]
list_3=[[0,0,0],
        [0,0,0],
        [0,0,0]]
for i in range(len(list_1)):#rows
    for j in range(len(list_1[0])): #columns
        for k in range(3):
            list_3[i][j]=list_3[i][j]+list_1[i][k]*list_2[k][j]
             
print(list_3)

