# Multiple Turtles
# Nov 30, 2026

import turtle, random
# Boilerplate

wn = turtle.Screen()
wn.bgcolor("black")
wn.setup(700, 700)

# Create Multiple Turtles
turtle_list = []
color_list = ["red", "green", "blue", "orange", "yellow"]

NUM_TURTLES = 150 #all caps → Constant
angle = 360/NUM_TURTLES


turtle.tracer(False)
# Turtle Creation
for i in range(NUM_TURTLES):#[0,1,2,3
    temp = turtle.Turtle()
    temp.color(random.choice(color_list))
    temp.left(i*angle)
    temp.speed(0)
    temp.up()
    temp.shape("turtle")
    turtle_list.append(temp)

# Loop through all turtles, giving instructions
for i in range(200):
    for t in turtle_list:
        t.fd(5)
        t.left(2)
        if i%10 == 0:
            t.stamp()
    turtle.update()

wn.exitonclick()


