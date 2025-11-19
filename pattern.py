for i in range(1,9):
    for j in range(1,9):
        if(i==1 and j<9 or i==8 and j<9 or j==1 and i<9 or j==8 and i<9):
            print("*",end="")
        else:
            print(" ",end="")
    print()
