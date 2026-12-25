# import colorsys
# import math
from turtle import *

import turtle
color("orange","yellow")
turtle.bgcolor("black")
begin_fill()

while True:
    fd(200)
    left(170)
    if abs(pos())<1:
        break
end_fill()
done()
# t=turtle.Turtle()
# s=turtle.Screen()
# s.bgcolor("black")
# s.setup(800,800)
# t.speed(0)
# t.width(2)
# t.hideturtle()
# h=0
# for i in range(720):
#     c=colorsys.hsv_to_rgb(h,1,1)
#     t.pencolor(c)
#     r=220*math.sin(math.radians(6*i))
#     x=r*math.cos(math.radians(i))
#     y=r*math.sin(math.radians(i))
#     t.penup()
#     t.goto(x,y)
#     t.pendown()
#     t.circle(2)
#     h+=0.003
# t.penup()
# t.goto(0,-20)
# t.color("white")
# t.write("FOLLOW",align="centr",font=("Arial",24,"bolo"))
# turtle.done()

# turtle.bgcolor("black")
# turtle.pencolor("yellow")
# turtle.pensize(2)
# j=200
# for i in range(0,20):
#     turtle.forward(j)
#     j=j-10
#     turtle.lt(90)
# turtle.done()
# turtle.forward(100)
# turtle.left(90)
# turtle.forward(100)
# turtle.left(90)
# turtle.forward(100)
# turtle.lt(90)
# turtle.fd(100)
# turtle.done()

# Imp functions

# turtle.color("red","yellow")
# turtle.pencolor("green")
# turtle.pensize(6)
# turtle.fd(100)
# turtle.left(90)
# turtle.forward(100)
# # turtle.backward(200)
# turtle.done()
