#20/2/2026
#Revise the previous inheritence
b={"a":3,"b":1,"c":2}
c=list(b.items())
n=len(c)
print(n)
for i in range(n):
    for j in range(0,n-i-1):
        if c[j][1]<c[j+1][1] :
            c[j],c[j+1]=c[j+1],c[j]
           
dict_1=dict(c)
print(dict_1)

# arr=[1,2,3,7,5]
# target=12
# l1=[]
# x=0
# for i in len(arr):
#     l1.append(i)
#     if ==target:
#         print(l1)
# print(l1)       
# def square(n):
#     for i in range(n):
#         yield i*i
# t=square(5)
# print(next(t))

def fibonacci(x):
    if x==0:
        return 0
    elif x==1:
        return 1
    else:
        return fibonacci(x-1)+fibonacci(x-2)

def call_fib(x):
    for i in range(0,x):
        yield fibonacci(i)     
t=call_fib(22)   
print(next(t))
print(next(t))
print(next(t))
print(next(t))
print(next(t))
print(next(t))
print(next(t))
print(next(t))
print(next(t))


# arr=[1,2,3,7,5]
# target=12
# sum=0
# start=0
# for i in range(len(arr)):
#     sum+=arr[i]
#     while
    
        
        
# print(arr)