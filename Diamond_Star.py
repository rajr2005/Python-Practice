for i in range(1,10):
    for j in range(1,10-i):
        print(" ",end="")
    for k in range(1,i+1):
        print("*",end=" ")
    print()
for i in range(8,0,-1):
    for j in range(0,9-i):
        print(" ",end="")
    for k in range(1,i+1):
        print("*",end=" ")
    print()
