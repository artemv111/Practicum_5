n,m,k=map(int,input().split())
r=[n,m,k]
first=max(r)
third=min(r)
r.remove(max(r))
r.remove(min(r))
print(first,r[0],third)