#difference between identity operator and == operator in list

a=["java","python","c++"]
b=["java","python","c++"]
c=a
print(a is b)
print(a ==b)
print(a is c)
print(a==c)

#for tuple
a=("java","python","c++")
b=("java","python","c++")
print(a is b)
print(a==b)

#string
a="python"
b="python"
print(a is b)   #identical
print(a==b)     #equal
