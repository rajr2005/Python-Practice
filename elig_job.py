age=int(input("enter your age:"))
if age>=18:
    print("Your age is eligible!!")
    ex=int(input("Enter your work experience:"))
    if ex>0:
        print("You are eligible for this job")
    else:
        print("you are not eligible for this job")
else:
    print("You are under 18.So you are not eligible")
