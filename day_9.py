#29/1/26
#dictionary

dict_1={"name":"saurab",
      "class":5,
      "roll_no":19}

class_student=dict(name="name",class_=4,roll_no=21)
print(class_student)

print(dict_1["class"])
print(dict_1.get("class"))

print(dict_1)

print(dict_1.get("cat","not found"))

#from keys
l1=["math","english","science"]
subject_score=dict.fromkeys(l1,0)
print(subject_score)

#update in dictionary
class_student["adress"]="punjab"
class_student["name"]="Yudhveer"
print(class_student)

#add two dictionaries
dict_2={"mob_no":345252,}
class_student.update(dict_2)
print(class_student)

str="Hello world"
x={}
for i in str:
   #print(i,str.count(i))
   #x=dict(i=str.count(i))
   if i in x:
       x[i]+=1
   else:
       x[i]=1
print(x)

str_1="werevwedf"
x={}
for i in str_1:
    x.setdefault(i,0)
    x[i]+=1
print(x)


d2={"aman":[98,89,48],
    "rahul":[56,86,98],
    "sahil":[86,78,76]}
result={}
for i,j in d2.items():
    print(f"{i} avg {sum(j)/len(j)}")
    
#dictionary comprehension

d3={i:i**2 for i in range(1,6)}  
print(d3)
    
d4={i:{sum(j)/len(j)}  for i,j in d2.items()}
print(d4)
  
l2=["aman","raghve","suresh"]
l3=[1,2,3]
d5={}
for i in l3:
    d5=dict.fromkeys(l2,i)
print(d5)
    
#zip
ds={keyvalue for (keyvalue) in zip(l2,l3)}
print(ds)

message= "this is a python is python"
x=message.split()
print(x)
y={}
for i in x:
    y.setdefault(i,0)
    y[i]+=1
print(y)
    

d1 = {"x": 4, "2": 3, "4": 5}
d2 = {"x": 6, "1": 2}

result = {}
for key in d1:
    result[key] = d1[key]
for key in d2:
    if key in result:
        result[key] += d2[key]
    else:
        result[key] = d2[key]
print(result)

d1 = {"x": 4, "2": 3, "4": 5}
d2 = {"x": 6, "1": 2}
for key in d2:
    if key in d1:
        d1[key] += d2[key]
    else:
        d1[key] = d2[key]
print(d1)

#pop,popitems    
dict_1={"name":"saurab",
      "class":5,
      "roll_no":19}
#print(dict_1.pop("name"))
#print(dict_1.popitem())

for i,j in dict_1.items():
    print(i,j)

#print(dict_1.clear())
print(dict_1.__delitem__("name"))

dict_1={"name":"saurab",
      "class":5,
      "roll_no":19}

dict_1.setdefault("age",0)
print(dict_1)

dict_3={i:i*i for i in range(1,6)}
print(dict_3)

#nested dictionry - dictionary in dictionary
