import turtle

# Setup screen
screen = turtle.Screen()
screen.bgcolor("lightblue")  # background color

# Create turtle
t = turtle.Turtle()
t.color("black")
t.pensize(3)

# -----------------------
# DRAW SQUARE (using FOR loop)
# -----------------------
for i in range(4):
    t.forward(100)
    t.left(90)

# -----------------------
# MOVE TO TOP OF SQUARE
# -----------------------
t.left(90)
t.forward(100)
t.right(90)

# -----------------------
# DRAW TRIANGLE (using WHILE loop)
# -----------------------
count = 0
while count < 3:
    t.forward(100)
    t.left(120)
    count += 1

# -----------------------
# FINISH
# -----------------------
t.hideturtle()
turtle.done()
