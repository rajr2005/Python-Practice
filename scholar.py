m=int(input("enter marks:"))
if m>=85 and m<=100:
    print("your mark is eligible for scholarship application")
    a=int(input("enter attendence:"))
    if a>=90:
        print("you are eligible for scholarship application")
    else:
        print("Your attendence is low for apply this scholarship")
else:
    print("Your mark is low for apply this scholarship")
