t=(1,2,3,1,5,3,2,5,2)
print(t)
l=list(t)
l1=list(t)
count=1
for i in range (len(l)):
    for j in range (i+1,len(l1)):
        if l[i]==l[j]:
            count+=1
    print(l[i]," ",count," times")
    count=1
