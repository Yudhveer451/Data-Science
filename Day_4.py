#bitwas operator 
a=5
b=1
print(a<<b)
print(20>>2)

# identity 
x=10
y=10
print(x is y)

a=[1,2,3]
b=[1,2,3]
print(a is b)

x=(1,2)
y=(1,2)
print(x is y)

a="string"
b="string"
print(a is b)

#input
#var =input("Enter your name : ")
#print(var)

#print
print("hello" , end =" ")
print("world")
print('A','B','C' , sep="-")

#print("jaipur", 'ladakh' ,'delhi' ,sep="@")
x= ["jaipur", 'ladakh' ,'delhi']
print(*x , sep="@")

#escape character
print("str\\ning")
print("This \'is\' \"Hello\"")
print("he\bllo")

#indexing -----
#find the position 

#slicing
# extract the portion from string
#p[start:end:step]
a= "eat"
print(a[0:3:2])

p="string"
print(p[0:5:2])

print(p[::-1])

#check for palindrom 
#x="malayalam"
var_1 = input("Enter the string : ")
result= "palindrom " if var_1[0:]== var_1[::-1] else "not palindrom"
print(result)

#raw string - take the string asatise
print(r"\n")
x= ["Hello","python","world"]
print(*x,sep='\n\t',end='\n\t')


s="python"
s=s+"j"
print(s)

x="mandeep"
print(len(x))
print((x[0:3])+("*"*(len(x)-3)))



