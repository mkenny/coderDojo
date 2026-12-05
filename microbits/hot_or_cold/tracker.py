# Hot or Cold - the TRACKER (the one you carry).
# Flash this onto a second micro:bit and go looking for the beacon.
# It shows 0-5: 0 = cold (far away), 5 = hot (very close).
from microbit import *
import radio

GROUP = 7  # must be the SAME number as the beacon

radio.config(group=GROUP)
radio.on()

last_heard = 0  # when we last heard the beacon (the clock starts at 0)

while True:
    message = radio.receive_full()

    if message:
        last_heard = running_time()  # heard the beacon - write down the time
        msg, strength, time = message
        # Signal strength is about -40 when very close and -100 when far away.
        # Turn it into 0-5 "bars". Change the numbers to make it easier or harder.
        if strength > -50:
            bars = 5
        elif strength > -60:
            bars = 4
        elif strength > -70:
            bars = 3
        elif strength > -80:
            bars = 2
        elif strength > -90:
            bars = 1
        else:
            bars = 0
        display.show(bars)

    # No ping for 2 seconds? The beacon is out of range (or switched off).
    if running_time() - last_heard > 2000:
        display.show("?")

    sleep(50)
