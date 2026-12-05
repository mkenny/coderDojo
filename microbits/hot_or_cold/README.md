# Hot or Cold

Hide one micro:bit and find it with another. The closer you get, the higher the number.

You need **two micro:bits**.

## How to play

1. Flash `beacon.py` onto one micro:bit. It shows a small diamond when it's on.
2. Flash `tracker.py` onto the other micro:bit.
3. One person hides the beacon. The other walks around with the tracker:
   - `0` = cold, far away
   - `5` = hot, very close
   - `?` = can't hear the beacon at all

## How it works

The beacon sends a radio message 10 times a second. When the tracker receives one, it also gets the **signal strength**. A stronger signal means the beacon is closer.

The tracker can't tell which **direction** the beacon is in, only how close. Walk around and watch whether the number goes up or down.

## Tips

- If several teams are playing, each pair needs its own `GROUP` number (the same in both files).
- Walls, people and your hand over the micro:bit make the signal weaker, so the number jumps around a bit.
- If the numbers seem too high or too low, change `CLOSE` and `FAR` at the top of `tracker.py`. Making `FAR` smaller (like `-105`) shows bigger numbers from further away.

## Ideas to make it better

- Show a bar that grows up the screen instead of a number.
- Use the speaker (V2) to beep faster as you get closer.
- Hide several beacons, each sending its own name, for a treasure hunt.
