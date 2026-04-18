#30/1/26
#set--all element is hashable
#set is mutable

set_name={"hell0","world"}
print(set_name)
print(type(set_name))

#set_1={[1,2,3]}
#print(set_1)

#dict_1={[1,2,3]:3,
#        [3,4]:34,}
#print(dict_1)

set_1=set()
print(type(set_1))

set_name.add("python")
print(set_name)

set_name.update({"in","is","programming"})
print(set_name)

set_name.remove("in")
print(set_name)

set_name.discard("is")
print(set_name)

#set_name.remove("aer")   # remove gives error 
set_name.discard("sf")    # discard not give an error
print(set_name)

x=set_name.pop()    
print(x)
print(set_name)

set_name.clear()
print(set_name)

list_1=[1,2,2,3,4,4,5]
set_1=set()
for i in list_1:
    set_1.add(i)
print(set_1)
 
list_2=[]
for i in list_1 :
    if i not in list_2:
        list_2.append(i)
print(list_2)
        
#formula of set
#union - combine two sets
set_2={1,2,3,4}
set_3={4,3,5,6,7}
print(set_2.union(set_3))
print(set_2|set_3)       

#intersection -give the common elements
print(set_2 & set_3)
print(set_2.intersection(set_3))

#difference -remove the common elements /ouput-{1, 2}
print(set_2-set_3)
print(set_2.difference(set_3))

#symmetric difference /output-{1, 2, 5, 6, 7}
print(set_2^set_3)
print(set_2.symmetric_difference(set_3))

set_2={1,2,3,4}
set_3={4,3,5,6,7}
list_3=[]
for i in set_2:
    if i in set_3:
        list_3.append(i)
print(list_3)

#subset/superset
set_1={1,2,3}
set_2={1,2,3,4,5,6}
print(set_1.issubset(set_2))
print(set_2.issuperset(set_1))

#isdisjoint common -false ,not - true
print(set_1.isdisjoint(set_2))

#problem -
set_1={1,2,3}
set_2={1,2,3,4,5,6}
for i in set_1:
    if i not in set_2:
        print("set_1 is not subset of set2")
        break
else:
    print("set_1 is subset of set_2")
    
#if var_1[0:]== var_1[::-1]
#frozenset- immutable 
#not change /not perform operation 


#palindrom
#num=int(input("enter the palindrom number"))  
     
num = int(input("Enter a number: "))
original = num
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

if original == reverse:
    print("Palindrome number")
else:
    print("Not a palindrome number")


# set_2={1,[2,3]}
# print(set_2)