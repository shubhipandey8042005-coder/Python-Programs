#program to open file using open() function
f=open("Test.txt","r")    #by deafult read mode

#program to print the information related to a file
print("name of the file:",f.name)            #f is the object of file
print("file is closed:",f.closed)                #f.closed is sttribute
print("mode of the file is:",f.mode,"mode")
