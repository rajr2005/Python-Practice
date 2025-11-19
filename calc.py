a=int(input("Enter first number:"))
c=input("enter operator:")
b=int(input("Enter second number:"))
add=a+b
sub=a-b
mul=a*b
if b!=0:
    div=a/b
else:
    div="second number is zero"
if c=="+":
    print("Addition:",add)
elif c=="-":
    print("Substraction:",sub)
elif c=="*":
    print("Multiplication:",mul)
elif c=="/":
    print("Division:",div)
else:
    print("invalid operator")
