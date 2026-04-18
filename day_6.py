# list--------
#collection of multiple heterogenuis items

list_name= [1,'python',3.14,6]
print(list_name[-1])

s=" string"
print(list(s))

#list_name[start:stop:step]
#slicing
l1= [1,2,3]
s=l1.append(4) #it cannot return it update the original list
print(s)

print(l1)

l2=[10,20,19,21]
l2.insert(2,3)
print(l2)

l2.extend([15,22]) #extend
print(l2)

l3=[10,29]
l3.append("AB")
print(l3)
l3.extend("AB")
print(l3)

#remove ,pop, clear
l4= [10,20,30,40]
s=l4.remove(20) #enter the value which we want to delete
y=l4.pop() # if no argument then remove the last one otherwise give the index value
print(l4)
print(s)  # remove don't return the value 
print(y)  # pop return the value which was poped 

l5=[1,2,3,4,5]
l5.clear()
print(l5)

l6=[3,4,5,6]
del l6[0:3:2] # delete all the list and we can remove the specific elements also 
print(l6)

l7=[23,43,5,64,4,5,7,67]
del l7[2]
print(l7)

del l7[0:7:2]
print(l7)

#sort , reverse
l8=[2,3,2,46,57,3,2,32,457,11,34]
l8.sort(reverse=True)
print(l8)
l8.reverse()
print(l8)

l9=[1,4,10,32,20,4]
#l10="" if l9[]%5==0 else "value not multiple of 5"
#print(l10)

#index,count,
s=l9.index(4)
print(s)

x=l9.count(4)
print(x)

l10=[10,20] #cellocopy if change one then original also change
b=l10
b.append(50)
print(b)
print(l10)

#deepcopy not change in original one
l11= [12,20,30]
import copy
x=copy.copy(l11)
x=copy.deepcopy(l11)
x.append(233)
print(x)
print(l11)


list=[2,1,4,353,1,34,21,547,3]
print(sorted(list))
print(list)

list_name=[5,6,1,2]
b=list_name
list_name.append("b")
print(b)


list_1=[1,2,3,4,5,3,2,13,51,2,1]
list_2=[]
for i in list_1:
    if i not in list_2:
        list_2.append(i)
print(list_2)