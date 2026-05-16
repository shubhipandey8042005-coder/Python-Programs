#program to increment value to the next row

count=1
for i in range(1,5):
    for j in range(i):
        print(count,end=" ")
        count=count+1
    print()
    
