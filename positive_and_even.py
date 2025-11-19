num=int(input("Enter a number:"))
if num>0:
    print("positive")
    if num%2==0:
        print("Even")
    else:
        print("odd")
elif num<0:
    print("Negative")
    if num%2==0:
        print("Even")
    else:
        print("odd")
else:
    print("zero")
