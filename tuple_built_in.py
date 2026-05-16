#tuple built in methods

print("len() method:")
t=(1,2,3,4,5)
print(len(t))

print("tuple() method:")
#1
ls=(1,2,3,4,5)
t=tuple(ls)
print(t)
#2
s="Tuple"
t=tuple(s)
print(t)
#3
t=()
print(t)               #()


print("min() method:")
t=(11,34,65,91,32)
print(min(t))

print("max() method:")
t=(11,34,65,91,32)
print(max(t))

print("sum() method:")
ls=(43,56,23,12,34)
print(sum(ls))

print("count() method:")
t=(13,15,17,36,15)
print(t.count(15))

print("index() method:")
t=(13,18,20,10,18)
print(t.index(18))



