#variables are labels that reference the adderess of object
# variable reules - uses _ and small latters | not use the special character(&<$<*<_#,# etc ) spaces and data types 
#data type are the built in functions 
#data science -- extract the useful insights from raw data called data science
#all variable in the form of object 

import keyword
print(keyword.kwlist)  
#a=(4,)
#print(type(a))
isinstance(10,int)
isinstance('10',str)
isinstance(True,int)
type(True)==int
type(True)
num_1= 18
num_2 = 15
num_3 = 221
if (num_1%2 == 0):
    print("number 1 is even")
else:
    print("number_1 is odd")
    
if (num_2%2 == 0):
    print("number 1 is even")
else:
    print("number_1 is odd")
    
if (num_3%2 == 0):
    print("number 1 is even")
else:
    print("number_1 is odd")
    
result_1 = num_1%2
print("result is ",result_1)

result_2 = num_2%2
print("result is ",result_2)

result_3 = num_3%2
print("result is ",result_3)

a,b =10,20
print(a)
print(b)
a,b=b,a
print(a)
print(b)

isinstance(None ,int)

a="10"
print(type(a))
print(type(int(a)))

b= "name"
print(type(b))
print(type(int(b)))

c=10
print(type(c))
print(type(float(c)))

d="n"
print(type(d))

fruits = ['apple', 'banana', 'cherry']
a, b, c = fruits
print(a)
print(fruits)

a=5
b=4
print(a+b)
#list ----------
my_list = [1, 2, 3]
my_list.append(4)
print(my_list) 

my_list.insert(1, 5)
print(my_list) 

my_list.remove(2)
print(my_list) 

popped_element = my_list.pop(0)
print(my_list)         
print(popped_element)

#dict-------------
my_dict = {"name": "Ram", "age": 25}
new_dict = my_dict
new_dict["age"] = 37

print(my_dict)   
print(new_dict)

#set ------------
my_set = {1, 2, 3}
new_set = my_set
new_set.add(4)

print(my_set)    
print(new_set)

x= 3+5j
print(x.real , x.imag)