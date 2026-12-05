# Hot or Cold

Hide one micro:bit and find it with another. The closer you get, the higher the number.

You need **two micro:bits**.

**In this project you will:**

- Send radio messages from one micro:bit to another.
- Use the signal strength to tell how close the other micro:bit is.
- Use `if` / `elif` to turn a number into a score from 0 to 5.
- Use `running_time()` to notice when something has gone quiet.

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

## What's in this folder

- `beacon.py` – the micro:bit you hide
- `tracker.py` – the micro:bit you carry

## Build it yourself

Start with a new file in [python.microbit.org](https://python.microbit.org) and build each program a step at a time. Flash it after each step to check it still works. If you get stuck, look at `beacon.py` or `tracker.py`.

### The beacon

#### Step 1: Show that it's on

- Start with `from microbit import *` at the top.
- Show a small diamond with `display.show(Image.DIAMOND_SMALL)`, so you can see the beacon is switched on.
- Flash it. You should see the diamond.

#### Step 2: Turn on the radio

- Add `import radio` under the first line.
- Make a variable `GROUP = 7`. The beacon and tracker must use the **same** group number, like being on the same walkie-talkie channel.
- Set up the radio with `radio.config(group=GROUP, power=7)`. Power `7` is the strongest signal.
- Switch it on with `radio.on()`.

#### Step 3: Send a ping forever

- Add a `while True:` loop at the bottom.
- Inside it, send a message with `radio.send("ping")`, then wait with `sleep(100)`. That's 10 pings a second.

The beacon is finished. Flash it onto one micro:bit and put it to one side.

### The tracker

#### Step 1: Turn on the radio

- Start with `from microbit import *` and `import radio`.
- Use the **same** `GROUP` number as the beacon: `GROUP = 7`.
- Set up the radio with `radio.config(group=GROUP)` and switch it on with `radio.on()`.

#### Step 2: Listen for the beacon

- Add a `while True:` loop.
- Inside it, check for a message with `message = radio.receive_full()`. If nothing has arrived, `message` is `None`.
- Add `if message:` and inside it show a tick with `display.show(Image.YES)`.
- At the end of the loop (not inside the `if`), add `sleep(50)`.
- Flash it. With the beacon switched on, you should see a tick.

> No second micro:bit? You can test this step in the simulator: press play, then type anything into the **Radio** box and send it.

#### Step 3: How close is it?

- `radio.receive_full()` gives you three things in one go. Split them up inside the `if`: `msg, strength, time = message`
- `strength` is about `-40` when the beacon is very close and about `-100` when it's far away.
- Turn `strength` into a score from 0 to 5 with `if` / `elif`:

  ```python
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
  ```

- Replace the tick with `display.show(bars)`.
- Flash it and walk around with the tracker. The number should go up as you get closer to the beacon.

#### Step 4: Notice when the beacon has gone

Switch the beacon off and the tracker keeps showing the last number. Let's show `?` instead.

- Before the loop, add `last_heard = 0`. This remembers **when** we last heard the beacon. The micro:bit's clock starts at 0 when it switches on.
- Inside the `if message:`, as the first line, add `last_heard = running_time()`. `running_time()` is how many milliseconds since the micro:bit switched on.
- After the `if` (not inside it), check how long it's been quiet:

  ```python
  if running_time() - last_heard > 2000:
      display.show("?")
  ```

- 2000 milliseconds is 2 seconds. Flash it, then switch the beacon off. After 2 seconds the tracker should show `?`.

The tracker is finished. Go and hide the beacon!

## Tips

- If several teams are playing, each pair needs its own `GROUP` number (the same in both files).
- Walls, people and your hand over the micro:bit make the signal weaker, so the number jumps around a bit.
- If the numbers seem too high or too low, change the numbers in the `if` steps in `tracker.py`. For example, change `-90` to `-100` to still show 1 from further away.

## Ideas to make it better

- Show a bar that grows up the screen instead of a number.
- Use the speaker (V2) to beep faster as you get closer.
- Hide several beacons, each sending its own name, for a treasure hunt.
