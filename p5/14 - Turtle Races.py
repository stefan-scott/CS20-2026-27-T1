# Turtle Races
# Mr. Scott
# Dec 3, 2026
# Loops Review/Practice

import turtle
import random

window = turtle.Screen()
window.bgcolor('lightblue')
window.setup(600,400)

#create the turtles, and specify their attributes
lance = turtle.Turtle()
andy = turtle.Turtle()
lance.color('red')
andy.color('blue')
lance.shape('turtle')
andy.shape('turtle')

# move the turtles to their starting locations
andy.penup()

#ask andy to make finish line
andy.goto(250,150) # x=250
andy.down()
andy.goto(250,-150)
andy.up()

lance.penup()
andy.goto(-280,20)
lance.goto(-280,-20)

# your code goes here

# Final Race - Stop @ finish line...
print(andy.xcor(), lance.pos()[0])
while andy.xcor() < 250 and lance.xcor() < 250:
    andy.fd(random.randrange(1,7))
    lance.fd(random.randrange(1,7))
if andy.xcor() > lance.xcor():
    print("Andy is the GOAT")
    andy.up()
    andy.goto(0,0)
    andy.write("ANDY", font=('Arial', 30, 'normal'))
else:
    print("Lance could not be stopped!")

# Race 3 - One Loop, Random Speeds
# for i in range(120):
#     andy.fd(random.randrange(1,7))
#     lance.fd(random.randrange(1,7))

# Race 2 - Two Random Loops
# for i in range(random.randrange(50,100)):
#     andy.fd(6)
# for i in range(random.randrange(50,100)):
#     lance.fd(6)

# Race 1 - Single RND Move
# d = random.randrange(530,560)
# andy.fd(d)
# d = random.randrange(530,560)
# lance.fd(d)

window.exitonclick()