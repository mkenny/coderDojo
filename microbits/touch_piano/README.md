# Touch Piano

Turn your micro:bit into a piano. Touch the pins to play notes. No crocodile clips needed.

You need a **V2 micro:bit** (it has a speaker and a touch logo).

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

## Ideas to make it better

- Change the notes. Try `"D4:2"` or `"A4:2"`. The number after the colon is how long the note lasts.
- Play a whole tune when you touch the logo, like `music.play(music.BIRTHDAY, pin=None)`.
- Clip bananas or tinfoil to the pins with crocodile clips for a banana piano.
