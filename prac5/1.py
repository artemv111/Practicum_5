n=int(input())
if n%4==0 and n%100!=0: print('366')
elif n%4==0 and n%100==0:
    if n%400==0:
        print('366')
else: print('365')