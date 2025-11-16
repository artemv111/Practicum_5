n=int(input())
if n%10==1:
    print(n,'попугай')
elif n%10==2 or n%10==3 or n%10==4:
    print(n,'попугая')
else:
    print(n,'попугаев')