# L Systems Demo
# Mr. Scott
# Dec 14, 2026
# Accumulator, Strings, Turtle

# Boilerplate
import turtle, random

wn = turtle.Screen()
wn.setup(800,800)

t = turtle.Turtle()
t.speed(0)

# Functions
def apply_rules(ch):
    # Apply the L-System rules to a single char
    # ch → current character being considered
    # *** Need to UPDATE for each L-system ***
    if ch == "X":
        return "X+YF++YF-FX--FXFX-YF+"
    elif ch == "Y":
        return "-FX+YFYF++YF+FX--FX-Y"
    else:
        return ch

def process_string(orig_str): #ABBAB
    # Loop through our orig_str and apply
    # the rules to each character. (accumulator)
    next_str = ""
    for c in orig_str:
        next_str = next_str + apply_rules(c)
    return next_str

def create_L_system(num_steps, axiom):
    # using axiom as the initial string
    # run our process_str() method
    # num_steps times to yeild final str.
    current_str = axiom
    for i in range(num_steps):
        next_str = process_string(current_str)
        current_str = next_str
    return current_str

def draw_L_system(instructions, angle, dist):
    # Have the turtle make a drawing based
    # on the L-System instructions
    
    # speed control
    turtle.tracer(False)
    count = 0
    for cmd in instructions:
        if cmd == "F":
            t.forward(dist)
        elif cmd == "B":
            t.backward(dist)
        elif cmd == "+":
            t.right(angle)
        elif cmd == "-":
            t.left(angle)
        count += 1
        if count%2 == 0: #0, 10, 20, 30
            turtle.update()
    
# Main Code
commands = create_L_system(6, "FX")
print(commands)

# Reposition Turtle [OPTIONAL]
t.up()
t.goto (300,300) #??
t.down()

# How to change the L-System
# 1. cs20.ca PYTHON STRINGS →#4 turtle drawing
# 2. Update apply_rules() w/ new ruleset
# 3. update "commands" line w/ num_steps and axiom
# 4. update ANGLE in "draw_L_system()" function call
# 5.  optional - change the reposition

# Draw the L-System
#                     angle
draw_L_system(commands, 60, 3)


wn.exitonclick()