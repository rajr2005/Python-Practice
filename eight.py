h=int(input("Enter height for eight pattern:"))
for i in range(0,h):
    for j in range(0,h):
        if(i==0 and j<h or i==h-1 and j<h or j==0 and i<h or j==h-1 and i<h or i==h//2 and j<h):
            print("*",end="")
        else:
            print(" ",end="")
    print()
