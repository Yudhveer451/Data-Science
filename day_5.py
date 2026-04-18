# Attributes of string(upper,lower, title,capitalise,swapcase)--------------

s= "they're something"
print(s.title())
print(s.capitalize())
print(s.swapcase()) # if string is small then convert it into upper if upper then lower
print(s)

#find, rfind, index , rindex----------------
s1= "This is an cat"

print(s1.find("g"))      #if element is not present then give -1
print(s1.rfind("cat"))
print(s1.find("cat",0,4))

print(s1.index("cat"))   #if element not present give an error
print(s1.rindex("cat"))

#replace, count-----------
s= "This is a animal "
print(s.replace("animal","cat"))  #change in new mwmory location
print(s)

s2= "my name is yudhveer"
result= "name is found" if s2.find("yudhveer")!=-1 else "name is not found"
print(result)

s3= "my name is yudhveer"
result1= s3.replace("yudhveer","nikhil") if s3.find("yudhveer")!= -1 else "name is not found"
print(result1)

s4= "this is a cat and cat is very smart or cat is very fast"
print(s4.replace("cat","dog",2))
s4="this is a cat and cat is smart"
print(s4.count("is"))

#split-----------
s5="This,is,an,animal "
print(s5.split(","))

print(s5.split(",",2))
print(s5.rsplit(",",2))

s='''this is an animal.
there are the 
vatious species in animal 
and every animal live in 
different places  animals are 
live in forest and seas'''
print(s.splitlines())

#strip------------
#use to remove the white spaces

s="$hello$"
print(s.strip("$"))
print(s.lstrip("$"))
print(s.rstrip("$"))


s="$hello$ $world$"
print(s.strip("$"))
print(s.lstrip("$"))
print(s.rstrip("$"))

#join ------
s=["python", "is", "a","dynamic","language"]
s2= " ".join(s)
print(s2)

s=["python", "is", "a","dynamic","language"]
s2= "/".join(s)
print(s2)

#formatting --------------
print("my name is {name}".format(name="yudhveer"))

print("my name is {} roll no. is {} class {}".format("yudhveer","451","data science"))

name ="yudhveer"
class_ ="data science"
print(f'my name is {name} class is {class_}')

#digit is numeric or alphabet etc
#(isdigit, isaplha , isalnum , isspace)
s= "number"
print(s.isdigit())
print(s.isalpha())
print(s.isalnum())
print("\n".isspace())

#start with , endwith
s= input("enter an email :")
result ="email is true" if s.find("@")!=-1 else "email is invalid"
print(result)

s1= input("enter an email :")
user_name =s1.split("@") if s1.find("@")!=-1 else "email is invalid"
print(user_name[0])

s2= input("enter an email :")
result =s2.index("@") if s2.find("@")!=-1 else "email is invalid"
print(result)
user_name= s2[0:result]
print(user_name)

x="rahul is a is student"
print(x.find("is"))
print(x.rfind("is"))
print(x.find("student"))
print(x.rfind("student"))

