temp=int(input("Enter temperature:"))
if temp>=47:
    print("Hot")
elif temp<47 and temp>=29:
    print("Warm")
elif temp<29 and temp>=15:
    print("cool")
else:
    print("cold")
