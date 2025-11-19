a=["Abc","Def","ghi","jkl"]
b=["mobile","tv","bike","car"]
for i in range(len(a)):
    for j in range(i,i+1):
        print(f"{a[i]} bought {b[i]}")
