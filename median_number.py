n=int(input("Enter First number:"))
a=int(input("Enter second number:"))
b=int(input("Enter third number:"))
if ((a>b and b>n) or (n>b and a>b)):
    print("Median is ",b)
elif((b>a and a>n) or (n>a and a>b)):
    print("Median is ",a)
else:
    print("Median is ",n)
