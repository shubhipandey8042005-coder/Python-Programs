#program to show the concept of built in dictionary method

print("Built-in Methods")
print("len()Method")
d={"rollno":14,"name":"priya","course":"BCA"}
print(len(d))

print("Clear()Method")
d={"rollno":14,"name":"priya","course":"BCA"}
d.clear()
print(d)

print("Keys()Method")
d={"rollno":14,"name":"priya","course":"BCA"}
print(d.keys())

print("values()Method")
d={"rollno":14,"name":"priya","course":"BCA"}
print(d.values())

print("items()Method")
d={"rollno":14,"name":"priya","course":"BCA"}
print(d.items())

print("pop()Method")
d={"rollno":14,"name":"priya","course":"BCA"}
d.pop("rollno")
print(d)

print("update()Method")
d={"rollno":14,"name":"priya","course":"BCA"}
d.update({"age":12})
print(d)

print("update()Method")
d1={"rollno":14,"name":"priya","course":"BCA"}
d2={"rollno":12,"name":"riya","age":22}
d1.update(d2)
print(d1)







