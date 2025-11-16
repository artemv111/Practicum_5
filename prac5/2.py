from turtle import *
tracer(0)
screensize(10000, 10000)
x_сenter=float(input('xc='))
y_center=float(input('yc='))
r=float(input('r='))
x=float(input('x='))
y=float(input('y='))
size=10
penup()
goto(x_сenter*size,y_center*size)
pendown()
circle(r*size)
penup()
goto(x_сenter*size,y_center*size)
pendown()
dot(10,'black')
penup()
goto(x*size,y*size)
pendown()
dot(10,'red')
dist=((x-x_сenter)**2+(y-y_center)**2)**0.5
if dist<r:
    print('Точка внутри окружности')
elif dist==r:
    print('Точка на окружности')
else:
    print('Точка вне окружности')
done()