# Touch Piano: touch the pins to play notes.
# Hold the GND ring with one hand, then touch pin 0, 1 or 2 with the other.
# On a V2 micro:bit you can also touch the gold logo (no GND needed).
# Needs a V2 micro:bit for sound (V1 has no speaker).
from microbit import *
import music

# pin=None means "speaker only". Without it, the V2 also sends the sound
# out of pin 0, which stops pin 0 from sensing touch.

while True:
    if pin0.is_touched():
        display.show("C")
        music.play("C4:2", pin=None)
    elif pin1.is_touched():
        display.show("E")
        music.play("E4:2", pin=None)
    elif pin2.is_touched():
        display.show("G")
        music.play("G4:2", pin=None)
    elif pin_logo.is_touched():
        display.show("C")
        music.play("C5:2", pin=None)
    else:
        display.clear()
