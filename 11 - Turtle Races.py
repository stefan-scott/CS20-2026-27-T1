# Turtle Races
# Dec 3, 2026
# Mr. Scott
# Racing Turtles with Loops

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
# Andy, please make a finish line
andy.goto(250, 150) #x = 250
andy.pendown()
andy.goto(250, -150)
andy.penup()

lance.penup()
andy.goto(-280,20)
lance.goto(-280,-20)

# your code goes here
# Let the RACE BEGIN...

print(andy.xcor(), lance.pos()[0])
# Race 4 - actual use finish line
while andy.xcor() < 250 and lance.xcor()<250:
    andy.fd(random.randrange(1,7))
    lance.fd(random.randrange(1,4))
# determine the winner
if andy.xcor() > lance.xcor():
    print("Andy is the GOAT")
    andy.up()
    andy.goto(0,0)
    andy.down()
    andy.write("ANDY",True,font=('Arial', 30, 'normal'))
else:
    print("Lance could not be stopped")
# Race 3 - Single FOR loop
# for i in range(150):
#     andy.fd(random.randrange(1,6))
#     lance.fd(random.randrange(1,6))

# Race 2 - Two For loop w/ random repetitions
# for i in range(random.randrange(100,150)):
#     andy.fd(4)
# for i in range(random.randrange(100,150)):
#     lance.fd(4)
    
# Race 1 - Random Single Distance
# d = random.randrange(300,530)
# andy.fd(d)
# d = random.randrange(300,530)
# lance.fd(d)

window.exitonclick()


