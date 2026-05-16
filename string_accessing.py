#program to access the characters in a string using index

str="Hello World!"
print(str[0])      #H
print(str[5])      #count space also(blank)
print(str[11])     #!
#print(str[12])    #gives error when index is out of range

print(str[4+2])    #W
#print(str[1.5])   #index must be integer

print(str[-1])     #!
print(str[-12])    #H


