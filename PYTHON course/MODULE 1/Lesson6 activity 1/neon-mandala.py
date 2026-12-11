import turtle

window=turtle.Screen()
window.bgcolor('grey')
window.title('first python hunter')

arrow = turtle.Turtle()
arrow.speed('slow')

colors =["red","yellow","blue","orange"]
arrow.width(4)

for i in range(80):
 arrow.color(colors[i % len(colors)])
 arrow.forward(i * 3)
 arrow.right(91)


turtle.done()