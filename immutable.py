#program to show the concept of immutable
id(5)
a=5
print(id(a))
print("immutable data type:")
print("number")
a=10
print(id(a))
a=a+10
print(id(a))
print("string")
s="hello"
#s[0]="b"    #immutable data type(cannot change value )
print("tuple")
t=(10,20,30)
#t[0]=3

