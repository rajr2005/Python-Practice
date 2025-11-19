l=[]
a=int(input("Enter number of element:"))
for i in range(a):
    e=input("Enter a element:")
    l.insert(i,e)
print("Before List:",l)
print("Reversed List:",l[::-1])
