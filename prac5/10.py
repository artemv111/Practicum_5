n=str(input())
if len(n)==4 and (int(n)<1900 or int(n)>2050) and len(set(n))==4:
    print("OK")
else:
    print('ERROR')
