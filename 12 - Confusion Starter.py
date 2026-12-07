# Turtle Confusion Starter
# Mr. Scott
# Dec 3, 2026
# Drawing with shapes and patterns

# Set up Turtle import/boilerplate
import turtle
wn = turtle.Screen()
wn.setup(400,400)
t = turtle.Turtle()
t.speed(0)
def cross_shape(length):
    # draw a cross shape
    # aim to have turtle
    # start and end at same spot.
    # facing in same direction.
    for i in range(4): #[0,1,2,3]
        t.fd(length)
        t.left(90)
        t.fd(length)
        t.right(90)
        t.fd(length)
        t.left(90)

# Assignment Algoritm
# 1. Identify simple shape(s) used
# 2. Identify Pivot
#  - this is our target start/end spot
# 3. Write function to draw 1 simple shape
# 4. Call that function N times
#  - with correct rotation between

#Make a super cool shape with this cross
for i in range(120):
    cross_shape(i)
    t.left(3)

wn.exitonclick()
