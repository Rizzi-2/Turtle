import turtle

turtle.Screen().bgcolor("lightgreen")

pen = turtle.Turtle()

sides = 4
side_length = 100
angle = 360.0 // sides

for i in range(sides):
    pen.forward(side_length)
    pen.left(angle)

turtle.done()