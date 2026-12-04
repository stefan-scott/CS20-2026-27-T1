# Regular Polygons
# Mr. Scott
# Dec 1, 2026

import turtle

# Boilerplate - screen
wn = turtle.Screen()
wn.setup(600,600)

# Turtle
frank = turtle.Turtle()

# Function Definitions
def triangle_spec():
    # function to draw triangle starting
    # at current turtle(frank)'s position
    # spec - specific...function not general
    for i in range(3):
        frank.fd(100)
        frank.left(120)

def triangle_gen(cur_turtle, side_length):
    # A more general function for drawing a triangle
    # cur_turtle → a turtle object to control
    # side_length → (number) length of triangle edge
    for i in range(3):
        cur_turtle.fd(side_length)
        cur_turtle.left(120)
    
def square(cur_turtle, side_length):
    # same, but 4
    for i in range(4):
        cur_turtle.fd(side_length)
        cur_turtle.lt(90)

def pentagon(cur_turtle, side_length):
    # same, but 5
    for i in range(5):
        cur_turtle.fd(side_length)
        cur_turtle.lt(72)

def r_poly(cur_turtle, x, y, s):
    #add comment here... s → number of sides
    cur_turtle.up() #pen up
    cur_turtle.goto(x,y)
    cur_turtle.down()
    
    for i in range(s):
        cur_turtle.fd(200/s)
        cur_turtle.left(360/s)

r_poly(frank,-200,0,5)
r_poly(frank,0,0,9)
r_poly(frank,200,0,57)
    
    
# Main Code
# for i in range(1,200,3):
#     triangle_gen(frank, i)
# square(frank, 100)
# pentagon(frank, 100)

wn.exitonclick()