import turtle
turtle.Screen().bgcolor("purple")
turtle.Screen().setup(400,500)
polygon=turtle.Turtle()

for i in range(9):
    polygon.forward(110)
    polygon.left(40)

turtle.done()