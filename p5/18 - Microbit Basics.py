# Microbit Basics
# Mr. Scott
# Dec 15, 2026
# Don't save as microbit.py
# Display, Button, Accelerometer 

# install library: cs20-microbitio

# "Could Not Get a Prompt"
# 1. Press the RESET hardware button on microbit
# 2. Re-run your program (F5)
# ...you may need to try this more than once

import microbit, time
# microbit.display.scroll("Hello World!")

# DISPLAY
for letter in "Centennial":
    microbit.display.show(letter)
    time.sleep(0.3) #300ms

score = 25
microbit.display.show(score)

# BUTTONS .button_a  .button_b
#
# .is_pressed() - returns true if this button
#       is currently being pressed. Good for
#       capturing "button held" events, but not
#       good for single press events.
#
# .was_pressed() - returns true once per button
#       press.  Good for "single press" events
#       - calling this method also resets the
#         bit storing if the button was pressed

# BUTTONS  (+accel)
a = 0
b = 0
while True:
    x = microbit.accelerometer.get_x()
    
    if microbit.button_a.is_pressed():
        a += 1
    if microbit.button_b.was_pressed():
        b += 1
    print(f"a: {a}\tb: {b}\t x: {x}")