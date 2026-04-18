#5/2/2026
#functions
#args and kargs

def add_num(*a):
    return a
print(add_num(2,5))


def student_name(*x):
    print(f"Hello {x}")
student_name("Nikhil","yudhveer","mandeep")


def add_num(*a):
    sum=0
    for i in a :
        sum+=i
    return sum
print(add_num(2,5,4,5,34,634,2,5,25))


def animal_name(*n):
    list=[]
    for i in n:
        list.append(F"This is a {i}")
    return list
print(animal_name('cat','dog','horse','elephent'))
        

