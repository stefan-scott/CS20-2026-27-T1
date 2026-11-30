# Styling text in Python
# Mr. Scott
# Nov 27, 2026

# two NEW libraries:  colorama   emoji
# install:  tools→manage packages

import emoji, colorama
from colorama import Fore, Back, Style

# testing the emoji library
print(emoji.emojize("Testing an emoji :thumbs_up:"))
# add three emojis of your own
print(emoji.emojize(":cockroach: :cookie: :mechanical_arm:"))


# Testing text color and style (colorama)
# Fore → Text Color    Back → Highlight Color
# Style → changing the weight of the text
print(Fore.RED + "Red" + Fore.BLUE + "Blue" + Fore.RESET)
print(Back.YELLOW + "Yellow" + Back.MAGENTA + "Magenta" + Back.RESET)
print(Back.BLACK + Fore.GREEN + Style.DIM + "Dim" +
      Style.BRIGHT + "Bright" + Style.NORMAL + "Normal"
      + Back.RESET)

