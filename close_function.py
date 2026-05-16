f=open("Test.txt","r")

print("name of the file:",f.name)            #f is the object of file
print("file is closed:",f.closed)                #f.closed is attribute
f.close()                                                      #close is function
print("file is closed:",f.closed)
