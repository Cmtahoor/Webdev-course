print("=========================================")
print("              SOUTHWING🪽 ")
print("------------------------------------------")
print("     ⚙️|ENGINEERING DEPARTMENT|🛠️")
print("-----------------------------------------")
print("   BOEING 737 ENGINEERING DEPARTMENT")
print("=========================================")

import turtle

screen = turtle.Screen()
screen.bgcolor("blue")
screen.title("SOUTHWING🪽 BOEING 737")

designer = turtle.Turtle()
designer.speed("slow")
designer.hideturtle()
designer.pensize(3)
designer.color("white")


def construct(points, colour):
    designer.penup()
    designer.goto(points[0])
    designer.pendown()

    designer.color(colour)
    designer.begin_fill()

    for point in points[1:]:
        designer.goto(point)

    designer.goto(points[0])
    designer.end_fill()


# MAIN BODY
construct([
    (0, 190), (9, 165), (12, 100),
    (12, -130), (8, -175),
    (0, -195), (-8, -175),
    (-12, -130), (-12, 100),
    (-9, 165)
], "silver")


# LEFT MAIN WING
construct([
    (-10, 55), (-15, 45), (-145, -45),
    (-165, -60), (-155, -70),
    (-20, -20), (-12, -35)
], "grey")


# RIGHT MAIN WING
construct([
    (10, 55), (15, 45), (145, -45),
    (165, -60), (155, -70),
    (20, -20), (12, -35)
], "grey")


# LEFT TAIL WING
construct([
    (-8, -140), (-80, -180),
    (-75, -190), (-8, -165)
], "orange")


# RIGHT TAIL WING
construct([
    (8, -140), (80, -180),
    (75, -190), (8, -165)
], "orange")


# TAIL FIN
construct([
    (-8, -140), (-18, -185),
    (18, -185), (8, -140)
], "green")


# COCKPIT
designer.penup()
designer.goto(0, 165)
designer.dot(10, "cyan")


# BODY DETAILS
designer.color("yellow")
designer.pensize(2)

for y in range(90, -120, -20):
    designer.penup()
    designer.goto(-5, y)
    designer.pendown()
    designer.goto(5, y)


print("BOEING 737 STRUCTURE COMPLETE ✈️")
print("SOUTHWING ENGINEERING DEPARTMENT 🛠️")

designer.hideturtle()
turtle.done()
