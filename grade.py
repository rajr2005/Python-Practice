m=int(input("Enter mark:"))
if m>=85 and 100>=m:
    print("Grade A")
elif m<85 and m>=75:
    print("Grade B")
elif m<75 and m>=65:
    print("Grade C")
elif m<65 and m>45:
    print("Grade D")
else:
    print("fail!!")
