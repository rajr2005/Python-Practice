name=input("enter user name:")
n="raj"
password="raj@2005"
if n==name:
    print("user name correct")
    pw=input("enter your password:")
    if pw==password:
        print("Correct password")
        print("Logged in")
    else:
        print("wrong password")
else:
    print("Wrong user name!!")
