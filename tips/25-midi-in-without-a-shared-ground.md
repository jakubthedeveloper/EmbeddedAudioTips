# How does a MIDI input work without a shared ground?

> **In short:** The notes come in as current that lights a tiny LED inside a chip, the *optocoupler*, and the other half of the chip only sees the light. So no wire joins the keyboard's ground to your box, and the [MIDI](glossary.md#midi) cable can't close a [ground loop](glossary.md#ground-loop). The signal is turned over twice on the way, so the program reads it as it is, with nothing to invert.

## The question

Two of my devices are played over MIDI: my sampler, Samplotron, and a small synthesizer. Both have an ESP32 inside, a small processor, and the notes arrive at one of its pins, called *RX* (receive).

MIDI is a serial connection: ones and zeros, one after another, on one line. Two boards that talk like this usually need a second wire that joins their *grounds*, the zero from which each of them measures its voltages. But the MIDI specification forbids that at the input. So how does the box know what is a 0 and what is a 1?

There is a second puzzle. In a MIDI cable, current flows for a 0 and stops for a 1, which looks upside down. Does the program have to turn it back?

## What is going on

### Why the grounds stay apart

The keyboard and the sampler often play through the same mixer, so their audio cables already join their grounds once. If the MIDI cable joined them again, there would be a ring.

![A keyboard and a sampler, both connected to the same mixer with audio cables, drawn twice, with only the ground wires. On the left the MIDI input has no optocoupler and needs the ground wire of the MIDI cable, so keyboard, sampler and mixer make a closed ring where current can flow. On the right the MIDI input has an optocoupler. The ground wire of the MIDI cable ends at pin 2 of the sampler's socket, connected to nothing, only light goes across, and the ring is open. The audio cables still join both grounds at the mixer, once.](../images/midi_cable_closes_the_ring.svg)

You can hear the current in such a ring as hum or noise. [A ground loop between my sampler and the mixer](06-ground-loop-with-the-mixer.md) tells how that happens, and how I opened a ring in the power supply.

### From the cable to the RX pin

MIDI doesn't need a shared zero because it doesn't send a voltage to be measured. It sends current around a loop, out of one pin of the keyboard and back into another. The box only has to notice whether the current flows, and an LED does that.

The drawing follows the MIDI specification and the datasheet of the chip. It is not a drawing of my own box.

![Circuit in two halves. Left, the keyboard's MIDI OUT: 5 volts through 220 ohms to DIN pin 4, DIN pin 5 through 220 ohms to a switch that goes to the keyboard's ground, and DIN pin 2 on the keyboard's ground. The MIDI cable joins 4 to 4, 5 to 5 and 2 to 2. Right, the box: DIN pin 4 through 220 ohms to chip pin 2, the plus side of the LED in a 6N137 optocoupler. Chip pin 3, the other side of the LED, goes to DIN pin 5. A 1N4148 diode lies across the LED the other way round, with its bar on the side of the 220 ohms. DIN pin 2 is connected to nothing, never to the box ground. Light goes from the LED to a switch between chip pin 6 and chip pin 5, the box ground. Chip pin 6 goes to the RX pin, and 1 kilohm goes from there to 3.3 volts, never to 5 volts. Chip pin 8 gets 5 volts from the box, 100 nanofarads go from pin 8 to pin 5, and pin 7 stays free. 1: for a 0 the keyboard closes its switch, and current runs out of pin 4 and back into pin 5. 2: the current lights the LED. 3: the light closes the switch on the other side, and no wire goes across. 4: the closed switch pulls the RX pin down to about 0 volts. 5: with no current and no light the switch opens, and the 1 kilohm holds the RX pin at 3.3 volts. 1 kilohm is an example, the datasheet allows 330 ohms to 4 kilohms.](../images/midi_loop_light_and_rx.svg)

*DIN* is the round five-pin plug. Its pin 5 and pin 5 of the chip are two different things, so check which one a drawing means.

The 1N4148 does nothing in normal use. If pins 4 and 5 get swapped, the current goes through this diode instead of backwards through the LED, which can take only 5 V that way.

Chip pin 8 needs 4.5 to 5.5 V. On most ESP32 boards you can take it from the pin marked 5V or VIN when the board is powered over USB. If your box has its own supply, measure that pin with this supply too, and look for another point if it shows less than 4.5 V. The 100 nF [capacitor](glossary.md#capacitor) between chip pins 8 and 5 keeps this voltage steady, so put it close to the chip.

### Why there is nothing to invert

The signal is turned over twice: once by the keyboard, which sends current for a 0, and once by the optocoupler, which pulls the pin down when there is light.

![Three rows for one MIDI byte, the first byte of a note on channel 1. Row 1, what the keyboard sends: at rest 1, a start bit 0, then 0 0 0 0 1 0 0 1, a stop bit 1, and rest again. Row 2, the current in the cable: on for every 0, off for every 1 and at rest, so it is upside down. Row 3, the RX pin: 0 volts while the current flows and 3.3 volts while it doesn't, so it has the same shape as the bits again. At rest the pin is at 3.3 volts, as a serial input expects, so the program has nothing to invert. One bit lasts 32 microseconds. A drawing, not a recording.](../images/midi_two_flips.svg)

## What works in my devices

In my synthesizer the optocoupler is a 6N137, with its output held at 3.3 V by a resistor. The program doesn't invert anything, and tested on the device, the notes, the pitch bend and the modulation wheel all work. The sampler reads its MIDI input without inverting too.

## Why this way

**Why not just a wire?** An input without an optocoupler needs the keyboard's ground, and then the ring is back. The keyboard can also send up to 5 V, and a pin of the ESP32 takes 3.6 V at most. **Never connect the pins of a MIDI socket straight to the ESP32.**

**Why 5 V for the chip but 3.3 V at its output?** The 6N137 needs about 5 V to work. Its output is only a switch to ground, so the high level comes from the resistor, and you choose where that resistor goes. **To 3.3 V it is right for the ESP32. To 5 V it can damage the pin.** Check this on a ready-made MIDI module too, because its resistor can go to the same 5 V that feeds it.

The price is a few parts, and that this works in one direction only. A MIDI OUT is a separate circuit, and there is one with three wires and two resistors in [Can a car engine set the tempo of a drum machine?](46-drum-machine-and-car-engine.md#2-play-a-drum-machine-with-a-made-up-engine)

## Check it on your bench

### 1. Does the keyboard send?

Plug a MIDI cable into the keyboard's MIDI OUT and leave the other end free. A keyboard with only a USB socket can't be used here. Connect a red LED and a 220 Ω resistor in series between pins 4 and 5 of the free plug, with the long leg of the LED towards pin 4. The next drawing shows where the pins are. Play fast or move the pitch wheel. The LED should flicker faintly. If it stays dark, turn it round and try again.

### 2. Is ground really apart?

Unplug the box from everything and set a meter to continuity, the setting that beeps. Hold one probe on the box ground and touch pins 2, 4 and 5 of the MIDI IN socket and its metal shell with the other. All should stay silent.

This test finds a pin 2 connected to ground. The notes play just as well with that mistake, and only the ring comes back.

### 3. Does the light get across?

**Leave the wire to the RX pin disconnected until this test is done.** Build it with the power off, then switch the box on. Three AA batteries take the place of the keyboard.

![Top: a five-pin DIN socket with the notch on top. From the front, from left to right: 3, 5, 2, 4, 1, so pin 5 is on the left of pin 2 and pin 4 on the right. From the solder side it is a mirror image: 1, 4, 2, 5, 3. A plug seen from its pins looks like the solder side of the socket. Middle: the box is on, the keyboard is not connected, and the wire to the RX pin is disconnected. Three AA batteries, 4.5 volts, go through an extra 220 ohms to DIN pins 4 and 5. Never leave out the extra resistor. Meter A is between chip pin 6 and box ground, with the black probe on ground. Meter B is across the LED, with the red probe on chip pin 2 and the black one on chip pin 3. Bottom, three readings. 1, no battery: A 3.3 volts, B 0 volts. 2, plus to pin 4: A under 0.6 volts, B 1.1 to 1.7 volts, the light gets across. 3, plus to pin 5: A 3.3 volts, B about minus 0.7 volts, the 1N4148 protects the LED. A shows 5 volts: stop, and don't connect the RX pin. B shows about 0.7 volts in 2: the 1N4148 is turned round. B shows about minus 0.7 volts in 2: pins 4 and 5 are swapped. B shows about minus 4.5 volts in 3: the 1N4148 is missing. Datasheet limits and calculated values.](../images/midi_in_battery_test.svg)

**If meter A shows 5 V, stop and don't connect the RX pin:** the resistor at the output goes to 5 V instead of 3.3 V. Keep the extra 220 Ω in the battery wire. It limits the current if something in the box is wired wrong. Don't use a 9 V battery, because it can destroy the LED if the 1N4148 is missing.

One meter is enough, first in place A and then in place B.

Two more wrong readings can come from the box side of the chip. If A shows 0 V in reading 1, the resistor to 3.3 V is probably missing. If B is right in reading 2 but A stays at 3.3 V, look at the 5 V on chip pin 8 and the ground on chip pin 5.

### 4. The first bytes

1. Switch the box off and take the battery away. If the box has its own power supply, unplug it before you connect USB, so that the board never gets power from two places at once. Load [the test program](#going-deeper), which only prints what comes in.
2. Unplug USB and connect chip pin 6 to [GPIO22](glossary.md#gpio), the RX pin of my sampler. My synthesizer uses GPIO16, but a WROVER module needs that one for its memory. [How to check a pin](26-pin-already-taken.md) has a page of its own.
3. Plug USB in again and open the [serial monitor](glossary.md#serial-port) at 115200. It should say "ready". Connect the keyboard and press a key, then let it go. For middle C you should see something like this:

```text
90 3C 40
80 3C 40
```

`90` is a note that starts on channel 1, `3C` is middle C, and the last number is how hard you pressed. When you let go, some keyboards send `90 3C 00` instead of `80`, and some leave out a `90` that repeats.

| What you see | Where to look |
|---|---|
| No "ready" | Press the reset button with the monitor open, and check that the monitor is at 115200. |
| "ready", then nothing | The pin number in the program, the wire to RX, or a cable in the keyboard's MIDI IN instead of OUT. |
| Random numbers that don't match the keys | The speed, which has to be 31250, or an invert setting that is on. |

### 5. Is it still quiet with the mixer?

At the end, load your own program again, unplug USB, take the MIDI cable out and power the box from its usual supply. With the mixer turned down, connect both the box and the keyboard to it. Bring the level up slowly and listen to the silence. Then turn it down, plug the MIDI cable in, and bring it up to the same place. The noise should stay the same.

## Going deeper

**The test program** prints every byte that arrives. It was compiled for the ESP32 with Arduino, but not run on a board:

```cpp
#include <Arduino.h>

const int RX_PIN = 22;

void setup() {
  Serial.begin(115200);
  Serial2.begin(31250, SERIAL_8N1, RX_PIN, -1);   // -1: no sending
  Serial.println("ready");
}

void loop() {
  if (!Serial2.available()) return;
  int value = Serial2.read();
  if (value == 0xF8 || value == 0xFE) return;     // keyboards send these all the time
  if (value >= 0x80) Serial.println();            // a new message, a new line
  Serial.printf("%02X ", value);
}
```

The sampler opens its MIDI input with the same `Serial2.begin` line. A fifth value, `invert`, could follow. It isn't there, and it is `false` by default. The synthesizer uses Espressif's own driver and never calls the function that inverts the line.

**When you do need to invert.** If the output is built the other way, with the resistor to ground and the switch to 3.3 V, or if one more transistor follows it, the pin rests at 0 V and rises when the light comes on. Only then set `invert` to `true`. The 6N137 wired as on this page never needs it.

**The current.** With a 5 V keyboard and 1.4 V on the LED (calculated):

```text
(5 - 1.4) / (220 + 220 + 220) = 5.5 mA
```

The 6N137 typically needs 2.4 mA, but its datasheet promises only that 5 mA is enough. The MIDI specification asks for an input that needs less than 5 mA, and names the PC-900V and the 6N138 as acceptable. So on paper the 6N137 has almost no margin, although mine works with my keyboard. With a 3.3 V keyboard, which uses smaller resistors, the specification gives about 7.2 mA.

**The speed.** One bit lasts 32 µs, and the specification wants edges shorter than 2 µs. The 6N137 has about 23 ns up and 7 ns down with 350 Ω at its output. A slow optocoupler made for switching a power supply can blur the bits.

**The resistor at the output.** The ESP32 has one of its own inside, about 45 kΩ. It can stay on, but it can't replace the outside one, because the 6N137 datasheet allows 4 kΩ at most.

## Where this comes from

- Samplotron: [`midi.cpp`](https://github.com/jakubthedeveloper/Samplotron/blob/main/src/midi.cpp), the serial setup without inverting, and [`pins.h`](https://github.com/jakubthedeveloper/Samplotron/blob/main/include/pins.h), the RX pin
- Samplotron: [the MIDI step of the build guide](https://jakubthedeveloper.github.io/Samplotron/?scene=midi-wire), with the isolated input and its 3.3 V output
- My ESP32 synthesizer, which isn't public: the 6N137, the 3.3 V at its output and the test with a keyboard. How it makes its notes is in [Can a timer made for LEDs play in tune?](36-oscillator-from-an-led-timer.md)
- [MIDI 1.0 Electrical Specification Update (CA-033)](https://midi.org/5-pin-din-electrical-specs), the loop, the resistors and pin 2
- [6N137 datasheet, Vishay](https://www.vishay.com/docs/84732/6n137.pdf)
- [ESP32 datasheet, Espressif](https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf), section 5.3, the highest voltage on a pin
- [SDS-J datasheet, Same Sky](https://www.sameskydevices.com/product/resource/sds-j.pdf), page 3, the pins of the socket
- Arduino core for ESP32: [`HardwareSerial.h`](https://github.com/espressif/arduino-esp32/blob/master/cores/esp32/HardwareSerial.h), the `invert` value

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If the notes from your keyboard reach your box now, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/25-midi-in-without-a-shared-ground.md>
