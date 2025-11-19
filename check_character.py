c=input('enter a character:')
if c<='9' and c>='0':
    print('it is a number')
elif c<='z' and c>='a' or c<='Z' and c>='A':
    print('it is a alphabet')
else:
    print('it is a special character')
