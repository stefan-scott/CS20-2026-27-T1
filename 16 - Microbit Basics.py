# Micro:bit Basics
# Mr. Scott
# Dec 15, 2026
# Display, Buttons, Accel

# need library:  cs20-microbitio

# if you get "could not get a prompt" ERROR:
# 1. Press the RESET button on the micro:bit
# 2. Re-run your program from Thonny [F5]
# - might take a couple tries...

import microbit, time

# DISPLAY
# microbit.display.scroll("Hello World!")

for letter in "Centennial":
    microbit.display.show(letter)
    time.sleep(0.4) #400ms delay

microbit.display.clear() #blank out LEDs
time.sleep(0.5)

microbit.display.show(25)

# BUTTONS  .button_a   .button_b   
#
# .is_pressed()
# →if a button is currently being pressed. Good
#  for 'button held' events, not good for single
#  press.
#
# .was_pressed()
# → if the button has been pressed SINCE we last 
#   asked.  - good for capturing single press
#   - also resets the "button pressed memory"
#
a = 0
b = 0
while True:
    #Accelerometer measures tilt in 2 axis
    #x → left to right tilt (roll)
    x = microbit.accelerometer.get_x()
    
    if microbit.button_a.is_pressed():
        a += 1
    if microbit.button_b.was_pressed():
        b += 1
    print(f"a: {a}\tb: {b}\t x: {x}")
    

