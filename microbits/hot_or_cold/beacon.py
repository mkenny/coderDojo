# Hot or Cold - the BEACON (the thing you hide).
# Flash this onto one micro:bit and hide it somewhere.
# It sends a radio "ping" 10 times a second.
from microbit import *
import radio

GROUP = 7  # the beacon and tracker must use the SAME number.
           # If other teams are playing, pick a different number (0-255).

radio.config(group=GROUP, power=7)  # 7 = strongest signal
radio.on()

display.show(Image.DIAMOND_SMALL)  # so you can see it's switched on

while True:
    radio.send("ping")
    sleep(100)
