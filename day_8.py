#2D matrices

l1=[[1,2,3],[4,5,6],[7,8,9]]

for row in l1:
    for element in row:
        print(element)
        
#list comprehension
#list_name=[expresion for i in iterable if condition]
list=[i for i in range(0,5)]
print(list)

l2= [1,2,3,4,5,6,7,8,9,11,12]
l3=[i**2 for i in l2 ]
print(l3)

l4=[i for i in l2 if i%2==0]
print(l4)

#tuple
#count ,index
#list is slow then tuple , a
l5=[1,2,3,4,54,324,66,234,363]
j=l5[0]
for i in l5:
    if i>j:
        j=i
print(j)   
        
l6=[[1,2],[3,4]]
l7=[[2,3],[4,5]]
l8=[[0,0],[0,0]]

'''for row in range(len(l6)):
    for element in (len(l6[0])):
       l8[row][element]=l6[row][element]+l7[row][element]    

for i in l8:
    print(i)'''
    
l1=[[1,2],[2,3]]
l2=[[3,4],[4,5]]
l3=[l1[i][j]+l2[i][j] for i in range(len(l1)) for j in range(len(l1[0]))]

for x in l3:
    print(x)
    
