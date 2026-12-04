# Custom Turtle Shapes
# Mr. Scott
# Dec 3. 2026
# How to use register_shape()

# boilerplate
import turtle
win = turtle.Screen()
win.setup(700,700)

t = turtle.Turtle()

#Main Code Here
#'arrow','classic','circle','square','turtle'

# Custom Shapes must be registered
# coordinates are stored in a tuple
new_shape = ((-30,0),(0,-30),(30,0),(0,30))
turtle.register_shape("diamond", new_shape)

t.shape("diamond")
t.speed(0)
t.color("cadetblue")

# Using loops, Create an Argyle Pattern
x = -280
y = 280
t.up()
t.goto(x,y)


#use a loop to create row of 10 objs
for i in range(10):
    for j in range(10):
        t.stamp()
        t.fd(60)
    y -= 60
    t.goto(x,y)
t.hideturtle()


win.exitonclick()