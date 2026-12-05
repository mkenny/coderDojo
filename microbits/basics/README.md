# Basics

Your first micro:bit programs. Open a file in [python.microbit.org](https://python.microbit.org), plug in your micro:bit and click **Send to micro:bit**.

## Night light

The LEDs light up when it's dark, like a night light.

**In this project you will:**

- Measure light with the micro:bit's LEDs.
- Use a button to show a number.
- Use `if` / `elif` / `else` to turn the lights on and off.

### Try it

1. Flash `night_light.py` onto your micro:bit. In a normal room the LEDs light up.
2. Shine your phone light onto the LEDs. The night light turns off.
3. Take the phone light away and it turns back on.
4. Press **button A** to see the light level (0 = dark, 255 = bright).

The micro:bit's light sensor needs bright light, so indoors it usually reads 0, which counts as dark. That's why we use a phone light to pretend it's daytime.

### Build it yourself

Start with a new file and build it a step at a time. Flash it after each step to check it still works. If you get stuck, look at `night_light.py`.

#### Step 1: Measure the light

- Start with `from microbit import *` at the top.
- The micro:bit's very first light reading is always 0, so take one reading and throw it away: `display.read_light_level()`. Then wait a moment with `sleep(100)`.
- Add a `while True:` loop.
- Inside it, measure the light and keep it in a variable: `light = display.read_light_level()`
- Show the number when button A is pressed:

  ```python
  if button_a.was_pressed():
      display.scroll(light)
  ```

- At the end of the loop (not inside the `if`), add `sleep(200)`.
- Flash it. Press A in normal room light, then press A while shining your phone light on the LEDs. Write down both numbers.

#### Step 2: Turn the lights on in the dark

- Above the loop, make a variable `DARK = 5`. Any light level below this counts as dark.
- Make a picture with every LED on full brightness:

  ```python
  ALL_ON = Image("99999:99999:99999:99999:99999")
  ```

  Each `99999` is one row of 5 LEDs, and `9` means brightest.
- In the loop, after the button `if`, add:

  ```python
  elif light < DARK:
      display.show(ALL_ON)
  else:
      display.clear()
  ```

- Flash it. The LEDs should light up in the room and turn off when you shine your phone light on them.

The night light is finished.

### Ideas to make it better

- Show a moon picture instead of all the LEDs. Try `Image.ASLEEP`.
- Change `DARK` using the numbers you wrote down in Step 1.
- Make it fade: the darker it gets, the brighter the LEDs.
