l=[1,2,3,4,3,1,2,3]
li=[]
for i in l:
    if i not in li:
        li.append(i)
    else:
        print("First matching number index is:",l.index(i))
        break
