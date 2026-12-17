# L Systems
# Mr. Scott
# Dec 14, 2026
# Accumulator, Strings, L Systems

# Boilerplate
import turtle
wn = turtle.Screen()
wn.setup(700,700)

t = turtle.Turtle()
t.speed(0)


# Functions
def apply_rules(ch): 
    # Apply the applicable rule to a single
    # character.
    # --- needs to be UPDATED for each L-system
    if ch == "X":          #F (for)   B (back)
        return "X+YF++YF-FX--FXFX-YF+"  #+ (right) - (left)
    elif ch == "Y":
        return "-FX+YFYF++YF+FX--FX-Y"
    else:
        return ch
    
def process_string(orig_str): #BAB
    # Loop through our orig_str and apply
    # the rules to each character.
    new_str = ""
    for c in orig_str:
        new_str = new_str + apply_rules(c)
    return new_str

def create_L_system(num_steps, axiom):
    # beginning with string axiom
    # computer num_steps growth steps according
    # to the L system rules.
    current_str = axiom
    for i in range(num_steps):
        next_str = process_string(current_str)
        current_str = next_str
    return current_str

def draw_L_system(instr, angle, dist):
    # have the turtle make a drawing based
    # off the L-system instructions (one at
    # a time)
    #count = 0
    for cmd in instr:
        if cmd == "F":
            t.forward(dist)
        elif cmd == "B":
            t.backward(dist)
        elif cmd == "-":
            t.left(angle)
        elif cmd == "+":
            t.right(angle)
        turtle.update()
# Main Code
commands = create_L_system(6, "FX")
print(commands)

# Reposition Turtle
t.up()
t.goto(300,300)
t.down()

# To Change L-Systems
# 0. cs20.ca PYTHON STRINGS → #4 turtle drawing
# 1. update apply_rules() w/ new ruleset
# 2. update "commands" line w/ num_step + axiom
# 3. update ANGLE in draw_L_system() function call
# 4. [optional] update turtle reposition





# Draw the L-System
#                      angle  dist
turtle.tracer(False)
draw_L_system(commands, 60,    3)


wn.exitonclick()