#9/2/2026
#functions
#lambda function  - use for single line code /only sigle expression code,

#lambda argument : expression
is_even=lambda x:"even" if x%2==0 else print("odd")
print(is_even(10))

#find the square
cal_square=lambda x : x**2
print(cal_square(5))

#map() ---------------------------------------------------------------------
list_1=[1,3,4,5]
cal_square_1=list(map(lambda x: x**2,list_1))
print(cal_square_1)

list_3=[1,2,3,4]
list_4=[34,56,36,4]
con_str=map(lambda x:str(x),list_3)
print(list(con_str))

list_2=["aps","gps","dps","lps"]
upper_list=(map(lambda x:x.upper(),list_2))
print(list(upper_list))

list_1=[1,2,3,4,5]
list_2=[6,7,8,9,10]
cal_sum=map(lambda x,y:x+y,list_1,list_2)
print(list(cal_sum))

list_3=[10,15,19,20,22]
cal_sum_1=map(lambda x,y:x*y if x%2==0 and y%5==0 else 0,list_1,list_3)
print(list(cal_sum_1))

list_1=["aman","rahul","depaak","mandeep"]
list_2=[10000,12000,11000,14000]
list_3=[4,5,4.5,2.5]
salary_inc=map(lambda x,y,z:print(x,"salary increased ",y+(y*20/100))if z>=4.5
               else( print(x,"salary increse",y+(y*10/100)) if 4.5>z>3   else print(x,"salary increse",y+(y*5/100)))
               ,list_1,list_2,list_3)
print(list(salary_inc))


#filter ---------------------------------------------------------
list_5=[1,2,3,4,5]
list_6=filter(lambda x:x%2==0,list_5)
print(list(list_6))

list_7=["aman","rahul","nikhil","anand","yudhveer","ishan","Abc"]
vowel=("a","e","i","o","u","A","E","I","O","U")
list_8=filter(lambda x: x.startswith(vowel) ,list_7)
print(list(list_8))

list_=filter(lambda x:x[0].lower() in 'aeiou',list_7)
print(list(list_))


#reduce----------------------------------------------------------
from functools import reduce
list_1=[1,2,3,4,5]
list_2=reduce(lambda x,y:x+y,list_1)
print(list_2)

list_3=reduce(lambda x,y:x if x>y else y,list_1)
print(list_3)

employes=[("emp_1",50000),("emp_2",40000),("emp_2",58000),("emp_2",12000)]
list_emp=filter(lambda x:x[1]>=50000 ,employes)
print(list(list_emp))