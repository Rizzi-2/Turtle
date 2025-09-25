import turtle
turtle.Screen().bgcolor("lightgreen")

pen = turtle.Turtle()

sides = int(input("Enter the side number:"))
side_length = 100
angle = 360.0 // sides

for i in range(sides):
    pen.forward(side_length)
    pen.left(angle)

turtle.done()