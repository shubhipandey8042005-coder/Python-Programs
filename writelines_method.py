#program to show the concept to write to a file using writelines() method
f=open("Test1.txt","w")
lines=["hello world\n","welcome to the world of python\n","Enjoy learning"]
f.writelines(lines)
f.close()
