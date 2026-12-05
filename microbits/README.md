# Micro:bits

Programming the BBC micro:bit with Python. Open a file in [python.microbit.org](https://python.microbit.org) (Chrome or Edge), plug in your micro:bit and click **Send to micro:bit**.

- [basics](basics/) – your first micro:bit programs.
  - `night_light.py` – the LEDs light up when it's dark. **Try it:** shine your phone light onto the LEDs to turn the night light off, then take it away to turn it back on. (The built-in light sensor needs bright light, so indoors it counts as dark.)
- [hot_or_cold](hot_or_cold/) – hide one micro:bit and find it with another using radio signal strength (needs two micro:bits)
- [touch_piano](touch_piano/) – touch the pins to play notes, no crocodile clips needed (needs a V2 micro:bit)

## What the micro:bit can sense

| Sensor | What it senses | Example |
| --- | --- | --- |
| Buttons | A, B, or both pressed; held down; pressed since last check; how many presses | `button_a.was_pressed()` |
| Light | Brightness 0–255, measured with the LEDs (needs bright light) | `display.read_light_level()` |
| Accelerometer | Tilt (x, y, z), gestures (`"shake"`, `"up"`, `"down"`, `"left"`, `"right"`, `"face up"`, `"face down"`, `"freefall"`), how hard it's moved | `accelerometer.was_gesture("shake")` |
| Compass | Direction 0–360° (0 = north), magnet strength | `compass.heading()` |
| Temperature | Roughly the room temperature in °C (reads a bit warm) | `temperature()` |
| Touch pins | Touching pin 0, 1 or 2 while holding GND | `pin0.is_touched()` |
| Touch logo (V2 only) | Touching the gold logo | `pin_logo.is_touched()` |
| Microphone (V2 only) | Loudness 0–255, claps and loud sounds | `microphone.was_event(SoundEvent.LOUD)` |
| Radio | Messages from other micro:bits, and signal strength (roughly how close they are) | `radio.receive()` |
| Pins (add-ons) | Switches (on/off) or add-on sensors like soil moisture (0–1023) | `pin0.read_analog()` |

## Project ideas

**Starter projects**
1. Name badge – scroll your name, a different picture on button A and B
2. Heartbeat – a beating heart animation
3. Dice – shake to roll and show 1–6
4. Thermometer – show the temperature on a button press
5. Night light – LEDs turn on when it gets dark ✅

**Games**
6. Rock, paper, scissors – shake to pick a random hand
7. Reaction timer – wait for the flash, press A as fast as you can
8. Catch the falling dot – tilt to move and catch falling pixels
9. Simon says – repeat a growing pattern of A/B arrows

**Using the sensors**
10. Step counter – a pedometer using the accelerometer
11. Compass – point to north
12. Spirit level – a dot that centres when the board is flat

**Two or more micro:bits (radio)**
13. Secret messages – send a picture to a friend's board
14. Hot potato – pass the potato by shaking before the timer runs out
15. Class voting – everyone votes A or B, one board counts
16. Hot or cold tracker – find a hidden micro:bit by signal strength ✅

**V2 board only (speaker and microphone)**
17. Clap-activated lights – clap to turn the LEDs on and off
18. Music player – play tunes, buttons change the song

**Bigger projects**
19. Space Rescue for micro:bit – the turtle game on a 5×5 screen, built up in steps
