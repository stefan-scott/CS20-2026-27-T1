# Regular Polygons
# Mr. Scott
# Dec 1, 2026
# Looking for patterns, generalization
# with Turtle

import turtle

# Boilerplate
wn = turtle.Screen()
wn.setup(600,600)

jim = turtle.Turtle()

# Function Definitions
def tri_simple(): # --specific--
    # function w/ basically no flexibility
    # - only turtle JIM can do this
    # - triangle size is fixed
    # - number of sides is fixed
    for i in range(3):
        jim.fd(100)
        jim.left(120)

def tri_gen(cur_turtle, side_length):
    # function w/ some flexibility
    # cur_turtle → turtle object to control
    # side_length → how long each edge is
    for i in range(3):
        cur_turtle.fd(side_length)
        cur_turtle.left(120)
    
def square(cur_turtle, side_length):
    # same, but for 4
    for i in range(4):
        cur_turtle.fd(side_length)
        cur_turtle.left(90)

def pentagon(cur_turtle, side_length):
    # same, but for 5
    for i in range(5):
        cur_turtle.fd(side_length)
        cur_turtle.left(72)
        
def r_poly(cur_turtle, x, y, n):
    # general for n sides
    cur_turtle.up() #lift the pen up
    cur_turtle.goto(x,y) #.teleport(x,y)
    cur_turtle.down()
    
    for i in range(n):
        cur_turtle.fd(200/n)
        cur_turtle.left(360/n)
    
# Main Code
jim.speed(0)
r_poly(jim, -200, 0, 6)
r_poly(jim, 0, 0, 10)
r_poly(jim, 200, 0, 19)


# pentagon(jim, 100)
# square(jim, 100)

# for i in range(1,200,4):#[1, 3, 5, ..., 199]
#     tri_gen(jim,i)
# tri_simple()

wn.exitonclick()