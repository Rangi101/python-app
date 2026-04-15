import turtle

# create screen
screen = turtle.Screen()
screen.title("Kids Drawing App")

# create turtle (pen)
pen = turtle.Turtle()
pen.speed(0)
pen.pensize(3)

# movement functions
def go_up():
    pen.setheading(90)
    pen.forward(20)

def go_down():
    pen.setheading(270)
    pen.forward(20)

def go_left():
    pen.setheading(180)
    pen.forward(20)

def go_right():
    pen.setheading(0)
    pen.forward(20)

# clear screen
def clear():
    pen.clear()

# keyboard controls
screen.listen()
screen.onkey(go_up, "Up")
screen.onkey(go_down, "Down")
screen.onkey(go_left, "Left")
screen.onkey(go_right, "Right")
screen.onkey(clear, "c")

turtle.done()