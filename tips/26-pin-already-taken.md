# Is this pin of my ESP32 really free?

> **In short:** A pin that comes out to a header can still belong to something else: a light on the board, memory inside the module, or another line of your own program. Look in four places before you solder: the drawing of the board, the datasheet of the processor, the datasheet of the module and your own list of pins. Then let the ESP32 pull the pin gently up and down, and a [multimeter](glossary.md#multimeter) shows if something pulls back.

## What I saw

DubVoxBox, my echo, has a red light on the panel. It should come on only when the voice is too loud, and [A clip light: comparator or code?](15-clip-light-comparator-or-code.md) tells how it decides. But as long as no part of the program used it, it was lit all the time.

The light is on [GPIO22](glossary.md#gpio), a pin of the ESP32 (the small processor that runs the box). On the audio board, an ESP32 Audio Kit V2.2, this pin comes out to a header, a row of contacts where you can connect your own parts. So it looks free.

## What was going on

The board has a small light of its own on the same pin, LED4. It's connected the other way round: mine goes from the pin to [ground](glossary.md#ground), and LED4 goes from 3.3 V to the pin. As long as the program doesn't set the pin, the two lights make one path from 3.3 V to ground, and the current runs through both.

![The same wiring drawn three times. From 3.3 volts the way goes down through the resistor R14 and LED4, both on the audio board, to the pin GPIO22, and from there through 680 ohms and the red panel light to ground. On the left the program hasn't set the pin yet. The pin lets go, current runs through both lights and both glow. In the middle the program sets the pin LOW, 0 volts. Only the light on the board is on. On the right the program sets the pin HIGH, 3.3 volts. Only the panel light is on. LED4 and R14 are from the schematic of the ESP32 Audio Kit V2.2, 680 ohms and the panel light are in my box. Currents not measured.](../images/pin_two_lights.svg)

## What worked

Now the program sets the pin to LOW as one of the first things it does. Checked on the box: the light is dark at rest, comes on with a loud voice, goes out shortly after, and makes no click in the sound.

I left LED4 where it is. It lights inside the box whenever my light is dark, and that does no harm. A short glow at power-on remains, because the program needs a moment to start.

With a light I can accept that. With a part that makes noise or moves, the same moment could be a thump or a kick. So the question isn't only if a pin is taken, but also what the other thing does to yours.

## Four places to look

No single document shows everything that uses a pin.

![A table with four rows: where to look, what I found there, and why it matters. 1, the board: search its schematic, every sheet. GPIO22 has a small light, which can light up your part before the program runs. 2, the processor: its datasheet. GPIO0, 2, 5, 12 and 15 are read at start, and some of them, held the wrong way, stop the box from starting. 3, the module: the drawing in its datasheet. It shows extra memory on GPIO16 and 17. If you use these pins, the program can crash, and the drawing of my board doesn't mention it. 4, the program: your list of pins and the libraries. GPIO21 had two names and one number, so two parts hang on one switch and nothing warns you. The numbers are for the classic ESP32 and the ESP32 Audio Kit V2.2.](../images/pin_four_places_to_look.svg)

### 1. The board

Open the schematic, the drawing of all connections on the board, and search for the pin on every sheet. GPIO22 is written `IO22` there. The header and LED4 are on one sheet, and the ESP32 is on another.

A wire can also change its name on the way. On my board IO13 goes into a block of small switches and comes out as `SD_DATA3`, `IO13_Key` or `JT_MTCK`, and the last one is the name on the header where you would connect your wire. So when you find the pin, follow the wire to its end, and search for the new name too.

The drawing can also be of a different version than the board on your desk. [Which pins to use](22-knobs-on-their-own-bus.md#which-pins-to-use) shows such a case, together with what hangs on each of the six pins of the header.

### 2. The processor

Some pins have a job in the first moment after power-on. The ESP32 reads them to decide how to start, and only then they become normal pins. Others can only listen, so they can't light anything. The list is in [Going deeper](#pins-to-check-first-on-a-classic-esp32).

### 3. The module

The *module* is the metal can with the ESP32 inside, and it can hold more than the processor. Mine has extra memory, where [the echo is kept](28-memory-for-echo-and-reverb.md). The drawing in the module's datasheet shows it on GPIO16 and 17. Look at that drawing with your own eyes, because it's a picture and a search doesn't find the pins.

My module has no contacts for these two, so nobody can take them by mistake. On other boards you can. Espressif's own DevKitC has GPIO16 and 17 on its header, and with a WROVER module on it the manual says that they are reserved.

### 4. The program

Your own code can take the same pin twice. An early version of my sampler, Samplotron, had these two pins in its list, here with a comment for each:

```cpp
constexpr int PA_EN = 21;      // switch of the speaker amplifiers
constexpr int OLED_RES = 21;   // reset of the screen
```

The names are different, so the program compiles without a word. Both parts were happy with HIGH, so the clash could stay hidden. Now the sampler needs the amplifiers off, because [its sound doesn't go through them](08-speaker-terminals-are-not-a-line-output.md).

![GPIO21 of the ESP32 goes to two parts at once: to the reset input of the screen, named OLED_RES, and to the switch of the speaker amplifiers, named PA_EN. With the pin HIGH the screen works and the amplifiers are on. With the pin LOW the screen is held in reset and the amplifiers are off. What I need now is a screen that works and amplifiers that are off. No level of the pin gives both. From the wiring and the program of an early version of my sampler, on the ESP32 Audio Kit V2.2.](../images/pin_two_jobs_one_switch.svg)

Libraries and the code that starts the sound take pins too, and you may not see it in your list. In my boxes GPIO0 sends out the clock of the [codec](glossary.md#codec), the chip that turns numbers into sound. My sampler's list still gives this pin a second name, for a signal from the chip that reads the encoders (knobs that turn without an end). The program doesn't use that signal, and the build guide says not to connect it.

## Can two things share a pin?

Sometimes yes. It depends on what the other one does.

| What is already there | What happens | Can you share? |
|---|---|---|
| A small light or a resistor | It pulls a little, also before your program starts. | Yes, if your part may be on for a moment. |
| A button to ground | Nothing, until somebody presses it. | Yes, if your program only listens on the pin. If the pin sends HIGH, a press can short it to ground, unless the drawing shows a resistor between them. |
| A chip that sends a signal | When one pulls up and the other down, it's a short circuit through both chips. | No. |
| A pin that is read at start | The box may not start, or not take a new program. | Only if your part leaves the pin alone at start. |
| Memory or the audio clock | The program can crash, or the sound can break. | No. |

Some chips are made for sharing, because each of them can only pull the wire down. That is how the knobs, keys and screen of a box fit on two pins: [Can my knobs share I2C wires with the audio chip?](22-knobs-on-their-own-bus.md)

Sharing isn't only a matter of digital pins. On the same board the microphone sits on the line input, and it took the high tones of my echo: [The microphone hiding on my line input](14-microphone-on-my-line-input.md).

## How to choose another pin

1. **Write down what your part needs.** Does the pin have to send, or only listen? May it be on for a moment at power-on? Many pins drop out here.
2. **Take a pin that passes all four places.** If there is none, take one with a neighbor you can live with, such as a light, or an unused button with a resistor between it and the pin.
3. **If you run out of pins, use fewer wires.** The screen of my sampler had five signal wires. Now it has two, and GPIO21 belongs to the amplifiers alone.
4. **Removing a part from the board comes last.** It's hard to undo, and the next person with the same board can't repeat your build.

Then write every pin into one file, with one name for each wire. That's where you will look for the next one. The same file can keep [the other facts about your board](44-measured-calculated-or-guessed.md), each with its source.

## Check it on your bench

The ESP32 has two weak resistors inside for most of its pins. One can pull the pin up to 3.3 V (a *[pull-up](glossary.md#pull-up)*), the other down to ground. They are so weak that almost anything else on the wire wins, and the meter shows it.

![Top: the ESP32 runs the test program. Inside it, one of two weak resistors, about 45 kilohms each, pulls the pin to ground for 5 seconds, and then the other pulls it to 3.3 volts for 5 seconds. The pin goes to the board, where something unknown may hang on it. A meter set to DC volts is between the pin and ground. Bottom, what the readings mean. About 0 volts at DOWN and about 3.3 volts at UP: nothing pulls, so at UP press every button except reset. Clearly above 0 volts at DOWN and about 3.3 at UP: something pulls up, a light, a resistor or another chip. About 0 at DOWN and clearly below 3.3 at UP: something pulls down, a light, a resistor or another chip. In between or jumping at both: a chip that sends, a knob, or a loose wire. The same reading both times, or it jumps: treat the pin as taken and don't connect your part to it. A pin that passes can still go to a chip that only listens, be read at start, belong to memory or be used in your program. Expected readings from the circuit, not measured. Nothing of your own is connected to the pin.](../images/pin_meter_test.svg)

Try it first on a pin that you know. On an Audio Kit without my panel, GPIO22 should stay clearly above 0 V at DOWN, because LED4 pulls it up. The buttons KEY1 to KEY6 on this board share a chain of resistors to 3.3 V. So by the schematic GPIO5, 18, 19 and 23 can also stay above 0 V at DOWN, and more than one button can move them. GPIO18 and 23 carry my panel all the same.

1. Unplug everything and take your own parts off the pin. If the board has speakers, disconnect them, because a pin can switch their amplifiers on.
2. Write the number of the pin into the [test program](#the-test-program). Plug in only the USB cable and upload the program. If the computer finds no serial port, try the other USB socket.
3. Set the meter to DC volts. With the USB cable out, put one jumper wire on GND and one on the pin, and clip the black probe to the first and the red one to the second. You need a free hand for the buttons. **Don't let a wire or a probe touch two contacts at once.** On the Audio Kit GND sits right next to 3.3 V on header P4, and that would be a short circuit.
4. Plug the USB cable in and open the serial monitor at 115200. Read the meter when it says DOWN and when it says UP, and compare with the picture. **If the reading is the same both times, near 3.3 V, near 0 V or in between, or if it jumps, treat the pin as taken by another chip and choose a different one.** Don't connect your part to it.
5. Leave the wires there and press the buttons on the board one by one, except reset. If a button takes the reading at UP down, it's on your pin. If several do, look for the one that takes it down the most.
6. Unplug, connect your part and load your own program. Then unplug the box and plug it in again ten times. It should start every time, and the part should do nothing strange before the program runs.
7. Upload the program once more with the part connected. If that works only without the part, the pin is probably one of those read at start, or it belongs to the serial port.
8. Turn the mixer down, connect the box and bring the level up slowly. Play a long sound and use the new part. The sound should stay the same.

## Going deeper

### The test program

It compiles for the ESP32 with Arduino, but it has not been run on a board. It refuses the pins that belong to the USB serial port or to memory, and those without resistors inside.

```cpp
#include <Arduino.h>

const int PIN = 22;                     // the pin you want to test

bool leaveAlone(int pin) {              // classic ESP32
  return pin == 1 || pin == 3           // USB serial
      || (pin >= 6 && pin <= 11)        // the program's memory
      || pin == 16 || pin == 17         // extra memory on some modules
      || pin >= 34;                     // no pull resistors inside
}

void setup() {
  Serial.begin(115200);
}

void loop() {
  if (leaveAlone(PIN)) {
    Serial.println("not a pin for this test");
    delay(5000);
    return;
  }
  pinMode(PIN, INPUT_PULLDOWN);
  Serial.println("DOWN: a free pin shows about 0 V");
  delay(5000);
  pinMode(PIN, INPUT_PULLUP);
  Serial.println("UP: a free pin shows about 3.3 V");
  delay(5000);
}
```

### Pins to check first on a classic ESP32

These come from Espressif's documents. The newer chips, such as the S3 and the C3, have other numbers.

| Pins | What is special |
|---|---|
| GPIO0, 2 | Read at start. GPIO0 LOW with GPIO2 LOW means "wait for a new program". |
| GPIO12 | Read at start. HIGH sets the supply of the flash memory to 1.8 V. If the memory needs 3.3 V, the board doesn't start. |
| GPIO5, 15 | Read at start, for less important things, such as the messages on the serial port. |
| GPIO1, 3 | The serial port, usually joined to USB. |
| GPIO6 to 11 | The memory with the program. |
| GPIO16, 17 | The extra memory, on modules that have it. |
| GPIO34 to 39 | Can only listen, and have no resistors inside. |
| GPIO0, 2, 4, 12 to 15, 25 to 27 | Can't read a voltage, such as a knob, while Wi-Fi is on. |

### Let the compiler find a double pin

This list stops the build when a number is in it twice:

```cpp
constexpr int PINS[] = {
  21,   // speaker amplifiers, on or off
  22,   // MIDI in
  23,   // panel, SDA
  18,   // panel, SCL
};

constexpr bool eachPinOnce() {
  for (int a : PINS) {
    int uses = 0;
    for (int b : PINS) uses += (a == b);
    if (uses > 1) return false;
  }
  return true;
}

static_assert(eachPinOnce(), "two parts want the same pin");
```

I checked it only with the compiler: with 21 written twice it gives the error. Put each wire in once, also when several chips share it, and add the pins that your libraries take.

It needs C++14 or newer. The Arduino core 3.x for the ESP32 has it. With core 2.x in PlatformIO add these two lines to `platformio.ini`:

```ini
build_unflags = -std=gnu++11
build_flags = -std=gnu++17
```

### The BOOT button

On the Audio Kit the BOOT button pulls GPIO0 and GPIO2 to ground through two transistors. GPIO0 carries the clock of the codec, so by the schematic a press while you play interrupts the clock. The program doesn't restart. That is the job of the other button, RST. This difference once pointed me at the wrong part: [One stray letter silenced my echo](39-one-stray-letter.md).

## Where this comes from

- DubVoxBox: [the task of the CLIP LED](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tasks/D10-clip-led.md), with the light that was always on and the check on the box, [`main.cpp`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/src/main.cpp), where the pin is set first, and [platform facts](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/platform/FACTS.md), with GPIO0, 16 and 22
- Samplotron: commits [cdfdfff](https://github.com/jakubthedeveloper/Samplotron/commit/cdfdfff), GPIO21 under two names, and [b778c4a](https://github.com/jakubthedeveloper/Samplotron/commit/b778c4a), the screen on two wires
- Samplotron: [`pins.h`](https://github.com/jakubthedeveloper/Samplotron/blob/main/include/pins.h) and [`codec_es8388.cpp`](https://github.com/jakubthedeveloper/Samplotron/blob/main/src/codec_es8388.cpp), the two uses of GPIO0 and the amplifiers that stay off, and [the build guide](https://jakubthedeveloper.github.io/Samplotron/tutorial/)
- [Schematic of the Audio Kit V2.2](https://github.com/johnradford49/ESP32-Audio-Kit/blob/main/esp32-audio-kit_v2.2_sch.pdf)
- [Specification of the ESP32-A1S module](https://github.com/johnradford49/ESP32-Audio-Kit/blob/main/Specifications/esp32-a1s_v2.3_specification.pdf) (a copy), figure 7, the extra memory on GPIO16 and 17
- [ESP32 datasheet](https://documentation.espressif.com/esp32_datasheet_en.pdf), the pins read at start, the extra memory and the resistors inside
- Espressif: [notes on every pin](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/gpio.html) and [the manual of the DevKitC](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html), with GPIO16 and 17 on a WROVER

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If this page helped you find a free pin before you soldered, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/26-pin-already-taken.md>
