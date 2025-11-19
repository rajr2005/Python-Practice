b=int(input("Enter units consumed:"))
if(b>=0 and b<=100):
    cost=b*1.5
elif(b>=101 and b<=200):
    cost=b*2.5
elif(b>=201 and b<=300):
    cost=b*4
else:
    cost=b*5
if cost<1000:
    cost=cost+cost*(10/100)
print("Total Bill:",cost)
