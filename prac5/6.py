n=int(input())
r=int(input())
e=int(input())
k=[n,r,e]
k.sort()
g=1
for i in range(len(k)-1):
    if k[i]==k[i+1]:
        g+=1
print(g)