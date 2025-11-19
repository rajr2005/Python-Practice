a=int(input("Enter a number:"))
if a>0 and a%2==0:
    print("it is positive and even")
elif a<0 or a%2!=0:
    print("It is negative or odd")
else:
    print("Zero")
