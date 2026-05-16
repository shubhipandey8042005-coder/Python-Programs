#program to show the concept of mutable
print("mutable data type")
print("list")
ls=[10,20,30]
print(ls)
print(id(ls))
ls[0]=3
print(id(ls))
print(ls)

print("dictionary")
d={"name":"riya","age":12}
print(d)
print(id(d))
d["name"]="ritu"
print(id(d))
print(d)

print("set")
s={10,20,30}
print(s)
print(id(s))
s.add(40)
print(s)
s.update({50,60})
print(s)
print(id(s))



