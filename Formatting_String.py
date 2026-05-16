# Program to demonstrate String Formatting

print("Example l:")
price=150
str="Price of the book is:{}"
print(str.format(price))



print("Example 2:")
name="riya"
gender="Female"
age=22
str="{} {} {}".format(name,age,gender)
print(str)

print("Example 3:")
name="Riya"
gender="Female"
age=22
str="Name is {},age is {} and gender is {}".format(name,age,gender)
print(str)

print("Example 4: formatting through indexing")
s1="python"
s2="c++"
s3="java"
str="{2} {0} {1}".format(s1,s2,s3)
print(str)
















      

