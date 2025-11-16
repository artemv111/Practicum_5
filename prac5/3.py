n=int(input())
q=n//1000
w=(n//100)%10
e=(n//10)%10
r=n%10
if q==r and w==e:
    print('настоящее')
else:
    print('кривое')