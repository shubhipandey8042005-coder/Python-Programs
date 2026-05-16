#program to show the concept of deleting elements in dictionary

print("Deleting elements in Dictionary")
d={"rollno":12,"name":"priya","course":"BCA"}
print(d)
del d["rollno"]
print(d)

print("Deleting whole Dictionary")    #del delete both object and elements 
del d
print(d)
