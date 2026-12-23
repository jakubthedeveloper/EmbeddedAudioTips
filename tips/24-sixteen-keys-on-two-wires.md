# Sixteen keys on two wires: how do I connect a keypad to an ESP32?

> **In short:** Put a small chip, an *[I2C](glossary.md#i2c) expander*, between the keypad and the ESP32, and sixteen keys take two pins instead of sixteen. The program checks the keys row by row, and it has to wait until a contact stops bouncing, or one press can play twice. Before you play it, find out in which order your keys really come out and what happens when you hold three of them.

## The question

Samplotron is my sampler, and it has a keypad with sixteen keys, four by four. Each key plays a [sample](glossary.md#sample). If every key had its own wire, the ESP32 (a small processor board) would need sixteen free pins, and an audio board usually doesn't have that many to spare.

So the keys get to the ESP32 in two steps:

keys -> 8 wires -> expander -> 2 wires -> ESP32

## How it works

The first step is inside the keypad. Its keys sit on a grid of four rows and four columns, called a *matrix*. A key does only one thing: when you press it, it joins its row to its column.

The second step is the expander, an MCP23017 in my box. It is a chip with sixteen pins of its own, which the ESP32 sets and reads over *I2C*, two wires that several chips can share. More about these two wires, and why the audio chip has its own pair, is in [Can my knobs share I2C wires with the audio chip?](22-knobs-on-their-own-bus.md)

![An ESP32 is joined by two wires, SDA on GPIO23 and SCL on GPIO18, to an MCP23017 expander at address 0x27, powered from 3.3 V. The expander has eight wires to a keypad: GPB0 to GPB3 are rows 1 to 4, GPB4 to GPB7 are columns 1 to 4. At each crossing there is a key, numbered 1 to 16 row by row. Rows, columns and numbers are as the program sees them. Row 2 is LOW and key 7 is held, so column 3 on GPB6 is LOW too. The other columns stay HIGH. Power the expander from 3.3 V, not 5 V, with the same ground as the ESP32. The current data sheet lists GPB7 as output only, so in a new build connect column 4 to GPA6.](../images/keypad_on_two_wires.svg)

All columns are held up by weak resistors inside the chip, so they normally read HIGH, which means about 3.3 V. The program pulls one row down to LOW, about 0 V, and looks at the columns. If one of them went down too, the key at that crossing is pressed. Then it lets the row go and does the same with the next one. Four rows make one *scan*.

A whole scan takes about 0.8 ms at the speed of my I2C wires (calculated), and my program starts one every 5 ms.

**If you write your own scan, let only one row be an output at a time.** The other rows must be inputs. If they are outputs set to HIGH, two keys held in the same column join a HIGH output to a LOW one, and that is a short circuit through the chip.

## One press, one note

A contact is a piece of metal that hits another one, and it bounces. For a few milliseconds it closes and opens several times. The program is fast enough to see this, and without a rule it could play the same sample twice.

![An example of a bouncing contact over 60 milliseconds. It closes at 3 ms, opens and closes three more times and is steady from 11.2 ms. The program looks every 5 ms: at 5 ms the key is pressed, at 10 ms it is not, from 15 ms it is. If every change counted, there would be two notes, at 5 and 15 ms. With the 35 ms wait, which starts again at each change, there is one note, at 50 ms. With another rule, play first and wait later, there is one note at 5 ms, and the key can play again only after it has read open for 35 ms. That rule is not in my box. The contact is an example, not a recording. The notes are calculated.](../images/one_press_many_touches.svg)

My program believes a key only when it has read the same for 35 ms. This works for the release too, so a key that bounces when you let it go doesn't play again.

The price is time. With a clean contact, the note starts 35 to 40 ms after the touch (calculated), and the way from the program to the loudspeaker comes on top. Bouncing makes it longer, as in the picture. The authors of [a paper on playing music with computers](https://nime.org/proceedings/2001/nime2001_011.pdf) put the limit for the whole delay at 10 ms. My wait alone is three and a half times that, and more than a quarter of a sixteenth note at 120 BPM. For starting a loop this is fine, but a fast hi-hat can feel late.

So most of the delay is the wait, not the scan. If you want to play drums on your keypad, you have two ways:

- **A shorter wait.** Make it shorter step by step, until one press sometimes plays twice, then go back by a good margin.
- **Play first, wait later.** Start the note at the first touch, and let the key play again only after it has read open for 35 ms without a break. With a clean contact the note then comes within about 6 ms of the touch (calculated), but a single spike of electrical noise is enough to play it. My program waits first, so a short spike does nothing.

A drum pad has a similar problem, and there about 3 ms are enough to decide. That is in [A hit or just a spike?](18-hit-or-spike.md)

## The fourth key that nobody pressed

Hold three keys that make three corners of a rectangle, and the program sees the fourth corner too. This is a *ghost key*.

![Two drawings of the same four keys: A and B in row 1, C and D in row 2, A and C in column 1, B and D in column 2. A, B and C are held, D is open, and the program has pulled row 2 LOW. Without diodes there is a way from column 2 through B, along row 1, through A, down column 1 and through C to row 2. Column 2 is LOW and the program thinks that D is pressed. With a diode at every key, its bar pointing to the row, column 1 is still LOW through C, but the way back through A is blocked. Column 2 stays HIGH and D is not pressed. One or two held keys never make a third one.](../images/ghost_key_and_diodes.svg)

My program does nothing about ghosts. When its code runs on a computer with a simulated keypad, three held keys give four notes. In the sampler this means a sample that nobody asked for, and it keeps playing, because letting a key go doesn't stop the sound.

You can live with it if you know the rule. One or two keys are always safe, and so are three keys in one row or in one column. If you need more:

- **Put a diode at every key.** A diode lets current through in one direction only, so the way back is closed. For the scan described here, the bar on the diode points to the row. You need to reach each key for this, so it is a plan for a keypad that you build from single switches. A finished keypad with only eight wires has no place for them.
- **Let the program refuse.** The simplest rule is to play only when exactly one key is pressed. That stops ghosts, but also every pair of keys played together. A milder rule is to play nothing new as long as the pressed keys make a full rectangle. My sampler has neither.

## The order had to be measured

Each key plays one [MIDI](glossary.md#midi) note, from 36 to 51, and the notes should go up along the rows of keys. The program knows the keys only by numbers from 1 to 16. On my keypad these numbers didn't run the way the keys do.

![Two drawings of the same keypad with sixteen keys. On the left the number that the program printed for each key: 1, 5, 9, 13 in the top row, then 2, 6, 10, 14, then 3, 7, 11, 15 and 4, 8, 12, 16, so 1, 2, 3, 4 run down the first column. In the middle a table: number 1 is note 36, number 5 is note 37, number 9 is note 38, number 13 is note 39 and so on. On the right the note of each key after the table: 36 to 39 in the top row, then 40 to 43, 44 to 47 and 48 to 51. Measured on my keypad, another one may give another order.](../images/key_order_measured.svg)

Numbers that jump by 4 along a row mean that rows and columns are swapped. What the program takes for a row is a column of my keypad. Without a correction the second key would play note 40 instead of 37.

You can't see this from outside, because the order of the wires on a keypad is not the same everywhere. So the program prints a number for every press. Press the keys one by one, write the numbers down, and you have the table.

Swapping the two groups of wires would fix my case too. A table in the program needs no soldering, and it works for any order.

## Before you connect it

**Power the expander from 3.3 V, not from 5 V.** The chip itself can take 5 V, but the ESP32 can't. A ready-made expander board often has resistors from SDA and SCL to its own supply, and with 5 V there they would bring 5 V to the pins of the ESP32.

**Don't leave the address pins open.** A0, A1 and A2 set the chip's address, and on a bare chip each of them has to go to 3.3 V or to [ground](glossary.md#ground). All three at 3.3 V give 0x27, as in my box. A ready-made board often does this for you with jumpers. Then don't add your own wires, because a pin that is already joined to ground and gets a wire to 3.3 V is a short circuit. RESET has to be at 3.3 V as well.

**Don't copy my GPB7.** My fourth column is on this pin, and its keys did answer when the order was measured. But the current data sheet says that GPB7 and GPA7 of the MCP23017 must be outputs, and a column is an input. In a new build use GPA6, which is free in my box too.

## Check it on your bench

1. **Find the rows and columns.** Unplug everything and take the keypad alone. Set a multimeter to the continuity test, the setting that beeps when two points are connected. Hold the top left key and find the two wires that beep. Do the same with the key to the right of it. The wire that beeps for both is the row. Go on until you have four rows and four columns.
2. **Check the voltage.** With the power off, connect only 3.3 V and ground to the expander, and on a bare chip also the address pins and RESET. Plug the power in and measure from its SDA to ground and from its SCL to ground. Both should be about 3.3 V. **If you see more than 3.6 V, don't connect them to the ESP32.** What to do when you see about 0 V is in [the same check on the page about I2C](22-knobs-on-their-own-bus.md#the-panel).
3. **Connect the rest.** Unplug the power and connect SDA, SCL and the keypad: rows to GPB0 to GPB3, columns 1 to 3 to GPB4 to GPB6, and column 4 to GPA6, not to GPB7 as in the picture of my box. Write your I2C pins into the test program below, plug in, upload it and open the [serial monitor](glossary.md#serial-port) at 115200 baud. It should say "ready". If you see nothing, press the reset button on the board. If it says "no answer from the chip", look at the address, RESET and at SDA and SCL, which are easy to swap.
4. **Write down the order.** Press each key once, from the top left, row by row. Every press should give one line, and holding a key should give no more. If a whole row or column is silent, its wire is loose.
5. **Look for ghosts.** Hold two keys next to each other in one row, then add the key below one of them. If a fourth number appears, your keypad has ghosts.
6. **Count the notes.** Now go back to your own program, with column 4 set to GPA6 there too. Start with the mixer down, bring it up a little, press one key twenty times and count the notes. More than twenty usually means that the wait is too short.

## Going deeper

**A test program** that prints the number of each key. It uses GPA6 in place of GPB7, and GPA7 and GPB7 must have nothing connected to them. It compiles for the ESP32 and gives the right numbers with a simulated keypad on a computer, but it has not run on my box, which has the older wiring.

```cpp
#include <Arduino.h>
#include <Wire.h>

const int SDA_PIN = 23, SCL_PIN = 18;       // your two I2C pins
const uint8_t CHIP = 0x27;                  // A0, A1 and A2 all at 3.3 V

// 0 to 7 is GPA0 to GPA7, 8 to 15 is GPB0 to GPB7
const uint8_t ROWS[4] = {8, 9, 10, 11};     // GPB0 to GPB3
const uint8_t COLUMNS[4] = {12, 13, 14, 6}; // GPB4, GPB5, GPB6, GPA6
const uint16_t NO_ROW = 0x7F7F;             // all inputs, but GPA7 and GPB7 outputs

bool held[16];

bool write16(uint8_t reg, uint16_t value) {
  Wire.beginTransmission(CHIP);
  Wire.write(reg);
  Wire.write(uint8_t(value));
  Wire.write(uint8_t(value >> 8));
  return Wire.endTransmission() == 0;
}

bool readPins(uint16_t &pins) {
  Wire.beginTransmission(CHIP);
  Wire.write(uint8_t(0x12));
  if (Wire.endTransmission(false) != 0) return false;
  if (Wire.requestFrom(CHIP, uint8_t(2)) != 2) return false;
  pins = Wire.read();
  pins |= Wire.read() << 8;
  return true;
}

void setup() {
  Serial.begin(115200);
  Wire.begin(SDA_PIN, SCL_PIN, 400000);
  bool found = write16(0x14, 0x0000)        // every output is LOW
            && write16(0x00, NO_ROW)        // but no row is an output yet
            && write16(0x0C, 0x7F7F);       // pull-ups
  Serial.println(found ? "ready" : "no answer from the chip");
}

void loop() {
  for (int row = 0; row < 4; row++) {
    uint16_t pins;
    if (!write16(0x00, NO_ROW & ~(1 << ROWS[row])) || !readPins(pins)) break;
    for (int column = 0; column < 4; column++) {
      int key = row * 4 + column;
      bool down = !(pins & (1 << COLUMNS[column]));
      if (down && !held[key]) Serial.printf("key %d\n", key + 1);
      held[key] = down;
    }
  }
  write16(0x00, NO_ROW);
  delay(50);                                // longer than the bouncing
}
```

**The wait in my program**, for each key after every scan, written shorter than in the project:

```cpp
if (down != lastRead) {          // something changed, start the wait again
  lastRead = down;
  changedAt = now;
}
if (down != stable && now - changedAt >= 35) {
  stable = down;
  if (down) playNote(NOTES[key]);
}
```

**Time.** I2C runs at 400 kHz, so one bit takes 2.5 µs. For each row the program writes 29 bits, waits 5 µs and reads with 39 bits, and at the end it lets the last row go with 29 more:

4 × (29 + 39) + 29 = 301 bits, and 301 × 2.5 µs + 4 × 5 µs = 0.77 ms

This is the time on the wires. The ESP32 adds a little of its own. At 100 kHz the same scan takes about 3 ms.

**The screen can hold the keys up.** In my box it is on the same two wires, and the same part of the program draws it and reads the keys. A full picture of 128 by 64 dots is 1024 bytes, which is at least 23 ms on the wires (calculated). A key pressed during that time waits until the picture is finished. This comes on top of the 35 ms.

**When the expander doesn't answer**, my program throws the whole scan away and starts the 35 ms again for every key. A failed scan can't play a note.

**The address** is 0x20 plus 1 for A0, 2 for A1 and 4 for A2, each when it is at 3.3 V. So up to eight of these chips can share the two wires.

**Which diode.** The column has to fall below 0.2 × 3.3 V = 0.66 V to count as LOW (data sheet), and the diode's own voltage is a part of that. A Schottky diode loses less than an ordinary one, so it leaves more room.

## Where this comes from

- Samplotron: [`input.cpp`](https://github.com/jakubthedeveloper/Samplotron/blob/main/src/input.cpp), the scan and the 35 ms wait, and [`pins.h`](https://github.com/jakubthedeveloper/Samplotron/blob/main/include/pins.h)
- Samplotron: [`keypad_mapping.h`](https://github.com/jakubthedeveloper/Samplotron/blob/main/include/keypad_mapping.h), the table with the measured order, and [its test](https://github.com/jakubthedeveloper/Samplotron/blob/main/test/test_ui/test_main.cpp)
- Samplotron: [technical documentation](https://github.com/jakubthedeveloper/Samplotron/blob/main/docs/documentation.md), "Matrix keypad"
- [MCP23017 data sheet](https://ww1.microchip.com/downloads/aemDocuments/documents/APID/ProductDocuments/DataSheets/MCP23017-Data-Sheet-DS20001952.pdf), revision D, Microchip
- The 10 ms: [Problems and Prospects for Intimate Musical Control of Computers](https://nime.org/proceedings/2001/nime2001_011.pdf), David Wessel and Matthew Wright

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If your keypad plays the right notes now, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/24-sixteen-keys-on-two-wires.md>
