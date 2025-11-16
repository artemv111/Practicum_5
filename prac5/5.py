ves=int(input())
rost=int(input())
ves1=ves*0.453592
rost1=rost*0.0254
res=ves1/(rost1**2)
n=round(res,2)
if n<16: print('выраженный дефицит массы тела')
elif 16<=n<=18.49: print('недостаточная масса тела')
elif 18.5<=n<=24.99: print('норма')
elif 25<=n<=29.99: print('избыточная масса тела')
elif 30<=n<=34.99: print('ожирение первой степени')
elif 35<=n<=39.99: print('ожирение второй степени')
else: print('ожирение третьей степени')