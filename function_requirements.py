#types of python function requirements

print("required arguements:")
def calculate(a,b):
    c=a+b
    print (c)
calculate(10,20)

print("default arguements:")
def fun(name,age=18):
    print("name:",name,"age:",age)
fun("john",19)
fun("roy")

print("keyword arguement:")
def display(s,i,f):
    print("string is:",s)
    print("integer value is:",i)
    print("floating value is:",f)
display(f=7.98,s="hello",i=9)
display(f=7.98,i=9,s="hello")

print("variable-length arguements:")
def fun(*subjects):
    for i in subjects:
        print(i)
fun("c++","java","python")



















