st=input("Enter a string:")
new=""
for c in st:
    if c.isdigit()==False:
        new+=c
print(new)
