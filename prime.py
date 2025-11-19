pcount=0

for i in range(2,101):
    dcount=0
    for j in range(1,i+1):
        if (i%j==0):
            dcount+=1
    if (dcount==2):
        print(i)
        pcount+=1
print("Total Count of Prime Numbers is :",pcount)
