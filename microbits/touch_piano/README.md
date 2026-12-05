# Touch Piano

Turn your micro:bit into a piano. Touch the pins to play notes. No crocodile clips needed.

You need a **V2 micro:bit** (it has a speaker and a touch logo).

**In this project you will:**

- Use the pins as touch buttons.
- Play notes with the `music` module.
- Use `if` / `elif` / `else` to choose what happens.

## How to play

1. Flash `touch_piano.py` onto your micro:bit.
2. Hold the **GND** ring with one hand.
3. Touch a pin with the other hand:

| Touch | Note |
| --- | --- |
| Pin 0 | C |
| Pin 1 | E |
| Pin 2 | G |
| Gold logo (no GND needed) | high C |

Try playing C, E, G, high C in a row.

## How it works

When you hold GND and touch a pin, a tiny, harmless current flows through your body. The micro:bit notices it and `pin0.is_touched()` becomes `True`. The logo works differently: it senses your finger without needing GND.

## What's in this folder

- `touch_piano.py` – the finished piano

## Build it yourself

Start with a new file in [python.microbit.org](https://python.microbit.org) and build the piano a step at a time. Flash it after each step to check it still works. If you get stuck, look at `touch_piano.py`.

### Step 1: Sense a touch

- Start with `from microbit import *` at the top.
- Add a `while True:` loop, so the micro:bit keeps checking for touches.
- Inside it, use `if pin0.is_touched():` to show the letter `"C"` with `display.show("C")`.
- Add `else:` and clear the screen with `display.clear()`.
- Flash it. Hold GND with one hand and touch pin 0 with the other. You should see `C`, and it should disappear when you let go.

### Step 2: Play a note

- Add `import music` under the first line.
- Under `display.show("C")`, play a note with `music.play("C4:2", pin=None)`.
  - `C` is the note, `4` is how high it is (the middle of a piano), and `:2` is how long it lasts.
  - `pin=None` means "play on the speaker only". Without it, the micro:bit also sends the sound out of pin 0, and then pin 0 stops sensing your touch.
- Flash it. Touching pin 0 should now play a note.

### Step 3: More keys

- Between the `if` and the `else`, add an `elif` for each new key:
  - `elif pin1.is_touched():` shows `"E"` and plays `"E4:2"`
  - `elif pin2.is_touched():` shows `"G"` and plays `"G4:2"`
- Remember `pin=None` on every `music.play`.
- Flash it. You now have three keys.

### Step 4: The logo key

- Add one more `elif`, for the gold logo: `elif pin_logo.is_touched():`
- Show `"C"` and play a high C: `"C5:2"`. The `5` makes it one step higher than `"C4:2"`.
- Flash it. Touch the logo with one finger (you don't need to hold GND for this one).

The piano is finished. Try playing a tune!

## Ideas to make it better

- Change the notes. Try `"D4:2"` or `"A4:2"`. The number after the colon is how long the note lasts.
- Play a whole tune when you touch the logo, like `music.play(music.BIRTHDAY, pin=None)`.
- Clip bananas or tinfoil to the pins with crocodile clips for a banana piano.
