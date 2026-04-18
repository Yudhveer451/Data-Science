#operators
# i > Arithmetic(+,=,-,/)
# 2 > comparision
x=23
y=44
    
result_1 = x%2==0
print(result_1)

result_2 = y%2==0
print(result_2)

num_1 = int(input("Enter the first value : "))
num_2 = int(input("Enter the second number : "))

greater = num_1 > num_2
print(greater)

less = num_1 < num_2
print(less)

not_equal = num_1 != num_2
print(not_equal)

greater_then_equal = num_1 >= num_2
print(greater_then_equal)

less_then_equal =num_1 <= num_2
print(less_then_equal)

## -----Logical operator ------------
print("----------- Logical operators (AND , OR , NOT)--------")
 # AND (if both are true then true *)
a = True
b = False
print (a and b)

 # OR (if one is true is true +)

 # NOT reverse the value 
x  = not False
print (x)

y  = not None
print (y)

#---- Assignment Operator (=,+=,-=,*=,/=,%=) > assigning the values--------
print ("-------Assignment operators (=,+=,-=,*=,/=,%=)-------")
num_x = 4
print(num_x)
num_x+=4
print(num_x)

num_2 = 5
num_2 -= 2
print(num_2)

num_x *=2
print(num_x)

num_3 = 34 
num_3/=2
print(num_3)

num_4 =37
num_4 //= 4
print(num_4)

num_5 = 67
num_5%=2
print(num_5)

#---------Bit wise operator (&,|,<<,>>,^,~)---------------
print ("--------- Bitwise(&,|,<<,>>,^(same bit 1 ,diff bit 0),~)-----------")
#  ---  &
num_6 = 2
num_7 = 5
print(num_6 & num_7)

print(num_6 | num_7)

a=5
b=6
print(a<<b) #mulitply by 2
print(a>>b) #divide by 2
print(a^b)
print(~b)


#--------- Identity(is,) check memory location is same or not ---------------
print("-----------identity------------")

#--------ternary----------
#print("---------ternary----------")

'''result = 'value_even' if a%2==0 else 'value_odd'
print(result)'''

#-- Identity --
a= [1,2]
b=[1,2]
print(a is b)
print(id(a))
print(id(b))

a= (1,2)
b=(1,2)
print(a is b)
print(id(a))
print(id(b))

#----------membeship opertor ----------
l1= [1,2,3]
print(3 in l1)

s="10+3**2"
print(eval(s))

print(type(10)==type(10.01))
print(10==10.0)

print(0.1 + 0.2 == 0.3)
print(0.1+0.3)
n=2
1<n<4 # chain comparision 
