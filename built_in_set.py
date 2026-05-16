#Built in methods(SET)

print("Add method")
numbers={1,2,3}
numbers.add(4)
print(numbers)        #{1,2,3,4}

print("Update Method")
set1={1,2,3,4}
set2={5,6,7,8,9}
set1.update(set2)
print(set1)                #{1,2,3,4,5,6,7,8,9}


print("clear() Method")
s={1,2,3,4,5}
s.clear()
print(s)                     #set()


print("Pop() Method")
s={9,4,6}
s.pop()
print(s)                     #4,6

print("Remove() Method")
s={9,4,6}
s.remove(6)
#s.remove(8)              #gives key error if element is not present in the set
print(s)                        #{9,4}

print("Discard() Method")       #if element is not present doesn't give error like remove()method
s={9,4,6}
s.discard(4)
s.discard(8)
print(s)                         #{9,6}

print("Set() method")
s=set()                          #empty set
print(s)                         #{}


print("Min() Method")
s={11,40,23,67,91}
print(min(s))

print("Max()Method")
s={1,40,23,67,91}
print(max(s))                   #91

print("Sum()Method")
s={34,12,63,92,44}
print(sum(s))                    #245


print("Union()Method")
a={1,2,3,4,5}
b={4,5,6,7,8}
print(a.union(b))               #{1,2,3,4,5,6,7,8}
print(b.union(a))               #{1,2,3,4,5,6,7,8}

print("Intersection()Method")
a={1,2,3,4,5}
b={4,5,6,7,8}
print(a.union(b))
print(b.union(a))
print(a.intersection(b))
print(b.intersection(a))

print("Difference()Method")
a={1,2,3,4,5}
b={4,5,6,7,8}
print(a.difference(b))
print(b.difference(a))


print("Symmetric_difference()Method")
a={1,2,3,4,5}
b={4,5,6,7,8}
print(a.symmetric_difference(b))
print(b.symmetric_difference(a))






















    
