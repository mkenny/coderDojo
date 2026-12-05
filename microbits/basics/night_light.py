# Night light: the LEDs turn on when the room gets dark.
# Try it: shine your phone light onto the LEDs - the night light turns off.
# Take the phone light away and it turns back on.
# Press button A to see the light level (0 = dark, 255 = bright).
from microbit import *

# The built-in sensor needs bright light, so indoors it usually reads 0.
# Shine a phone torch on the LEDs to pretend it's daytime.
DARK = 5  # below this number counts as dark - change it to suit your room

ALL_ON = Image("99999:99999:99999:99999:99999")

display.read_light_level()  # the very first reading is always 0, so skip it
sleep(100)

while True:
    light = display.read_light_level()

    if button_a.was_pressed():
        display.scroll(light)
    elif light < DARK:
        display.show(ALL_ON)
    else:
        display.clear()

    sleep(200)
