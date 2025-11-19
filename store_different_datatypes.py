l=[]
n=int(input("Enter number of elements:"))
for i in range(n):
    e=input("Enter elements:")
    if e.isdigit():
        e=int(e)
    elif e.count(".")==1 and e.replace(".","").isdigit():
        e=float(e)
    elif e=="True":
        e=True
    elif e=="False":
        e=False
    l.insert(i,e)
print(l)
print("Data type of elements:",[type(x)for x in l])
