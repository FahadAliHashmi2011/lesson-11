import turtle
turtle.Screen().bgcolor("orange")
turtle.Screen().setup(300,400)
polygon=turtle.Turtle
numSides =6
sideLength=70
angle=360.0/numSides
for i in range(numSides):
    polygon.forward(sideLength)
    polygon.right(angle)

turtle.done()