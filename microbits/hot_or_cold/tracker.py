# Hot or Cold - the TRACKER (the one you carry).
# Flash this onto a second micro:bit and go looking for the beacon.
# It shows 0-5: 0 = cold (far away), 5 = hot (very close).
from microbit import *
import radio

GROUP = 7  # must be the SAME number as the beacon

# Signal strength goes from about -40 (very close) to about -100 (very far).
# CLOSE shows 5, FAR shows 0. Make FAR smaller (like -105) to show
# bigger numbers from further away.
CLOSE = -40
FAR = -100

radio.config(group=GROUP)
radio.on()

last_heard = running_time()

while True:
    message = radio.receive_full()

    if message:
        msg, strength, time = message
        # Turn the signal strength into 0-5 "bars"
        bars = (strength - FAR) * 5 // (CLOSE - FAR)
        bars = max(0, min(5, bars))
        display.show(bars)
        last_heard = running_time()

    # No ping for 2 seconds? The beacon is out of range (or switched off).
    if running_time() - last_heard > 2000:
        display.show("?")

    sleep(50)
