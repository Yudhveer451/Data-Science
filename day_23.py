#18/2/2026
#file handling

import os

#make diaractory 
#os.mkdir("Mydiractory")

#make sub directory
#os.makedirs("Mydiractory/chapter_1")

#rename the directory
#os.rename("os_learning","new_folder"")

#get the current working directory 
#print(os.getcwd())

#current directory files / folders
# print(os.listdir("."))

#specific path 
# print(os.listdir("C:/Users/DELL/OneDrive/Desktop"))

#check file exist or not
# if os.path.exists("learn_os"):
#     os.remove("learn_os")
    
# import shutil
# shutil.rmtree("new_folder")   


#use this with no need to close the file
# with open("chapter_1","w") as file:
#     file.write("hello world\n")
#     file.write("python is easy")
# print("data written succesfully!")


#file  hendling
# file=open("chapter_1","w")
# file.write("Hello world \n")
# file.write("My name is yudhveer \n")
# file.write("I am leaning data science \n")
# file.close()

# file_2=open("chapter_1","r")
# print(file_2.readline())
# print(file_2.readline())
# file_2.close()

# file_3=open("chapter_1","a")
# file_3.write("this is new line\n")
# file_3.close()


# if os.path.exists("chapter_1"):
#     print("file eists")
# else:
#     print("file not exists")    

# with open("chapter_1","a") as file:
#     file.write("python is easy to lean\n")
#     file.write("day 23 of leaninig data science\n")
#     file.write("when we use with there is no need to close the file")
# print("data written succesfully!")

# with open("chapter_1","r") as file:
#     print(file.readlines())
    
# #binery read binary write

# source= "C:/Users/DELL/OneDrive/Desktop/download (2).jfif"  
# dest=r"C:/Users/DELL/OneDrive/Desktop/Data science/copy.png" 

# if not os.path.exists(source):
#     print("sourece file does nor exist")
# else:
#     with open(source,"rb") as f:
#         data = f.read()
        
#     with open(dest,"wb") as f:
#         f.write(data)
        
#     orginal_size=os.path.getsize(source)
#     copy_size = os.path.getsize(dest)
    
#     print("Image copy succesfully")
#     print(f"Original size {orginal_size}")
#     print(f"copy size {copy_size}")
    
# l1=[3,5,2,5,346,2,62,3]
# l2=[3,5,2,456,56,5,324]
# l3=[]
# for i in l1:
#     if i in l2 and i not in l3:
#         l3.append(i)
# print(l3)

# l4=[]
# for i in l1:
#     if i not in l2:
#         l4.append(i)
# print(l4)
# l1=[2,2,2,3,3,4,5,4,4,5,23,1,1]
# l4=[]
# l5=[]
# d1={}
# for i in l1:
#     if i not in l4:
#         l4.append(i) 
#         l5.append(l1.count(i))
# d1={x for x in zip(l4,l5)}
# print(d1)
# for i in d1.values(
        
  
      
       

        