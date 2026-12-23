# One stray letter silenced my echo

> **In short:** After I switched my box on, the echo was often missing. The [codec](glossary.md#codec) (the chip that turns sound into numbers and back) looked guilty and its start was changed twice, but the program had muted itself. One letter on the serial port, the connection to a computer, was enough to do that, and nobody had sent it. It was probably electrical noise. Now a command has to be a whole line, so a stray letter does nothing.

## What I heard

DubVoxBox is my echo and reverb box for voice and melodica. Often after power-on there was no echo and no reverb. The direct voice doesn't need the program, because [it stays analog all the way](10-keep-the-voice-analog.md), so what is left is a dry voice with nothing behind it.

The red clip light still reacted. So the sound came in and the program was running, but nothing came back out.

Pressing BOOT or RESET, two small buttons on the audio board, brought the echo back, sometimes only at the second or third press.

## What I tried

The clues pointed at the output of the codec. By the schematic, [BOOT doesn't restart the program](26-pin-already-taken.md#the-boot-button) on my board, it only interrupts the clock of the codec. If that helps, the codec must have started badly. It made sense, and it was wrong.

**First repair: start the codec in the order from its manual.** The old program switched parts of the chip on before all the settings were in place. With the new order the box went through six resets without an error. But a reset leaves the codec powered, so this test said nothing about switching the box on. At the first real power-on the echo was missing again.

**Second repair: restart the clocks inside the codec too.** This was one more step in the same direction, still without looking at what the program was sending to the chip.

Both repairs are gone from the program. It starts the codec in the old way, and the echo works.

## What was going on

The answer came from a box that was silent at that moment, and that nobody had restarted. The program prints a status line on the [serial port](glossary.md#serial-port) twice a second, and there it was: `wet=0`. [Wet](glossary.md#dry-and-wet) is the echo and reverb, and 0 means muted.

![The old program. The way of the echo from left to right: the input of the codec, the echo and reverb in the program, a mute in the program, and the output of the codec. The serial port, where a computer can be connected, leads to the mute, and only its letter x switches the echo off. What the checks showed while the echo was silent. The clip light still reacted, so sound came in. The status line kept coming, so the program ran. It said wet=0, so the mute was on. The codec got only zeros, and its 53 settings were the same as on a working box. The letter w, sent from a computer, brought the echo back without a restart. Where the x came from was not measured. The direct voice goes around all this on its own analog way.](../images/stray_where_the_echo_stopped.svg)

The mute was made for tests. You typed `x` to switch the echo off and `w` to switch it on again, one letter and no Enter. In the whole program only that `x` could mute the echo, and nobody had typed it.

So where did it come from? This part is not measured. Most likely it was noise on the serial input while no computer was connected. There is no loose cable on this input in my box, because a USB chip on the audio board drives it.

A serial wire rests at a high voltage, and a character is a short pattern of dips. The receiver can't know who made them. If the wire isn't held firmly, noise can pull it down too, and two dips of the right length, at the right distance, are an `x`:

![The voltage on the serial wire during one character, for three cases. At rest the wire is high, 3.3 volts. For the letter x it dips twice: low for 35 microseconds, high for 35, and low for 9. For the letter w it dips three times, 9 microseconds each, with 26 between them. A single dip on its own, however long, gives no letter. The one drawn is 35 microseconds long. Calculated for 115200 baud. The noise on my box was not recorded.](../images/stray_two_dips_make_an_x.svg)

A stray `x` also explains why RESET helped, because the program always starts with the echo on. It doesn't explain BOOT. But the mute doesn't rest on the buttons: the status line said `wet=0`, the codec got only zeros, and a `w` brought the echo back.

## What worked

A command is now a whole line: `wet off` or `wet on`, and then Enter. Everything else is thrown away.

![What arrives on the serial port and what happens to the echo, with the old program that took single letters and the new one that takes whole lines. The letter x alone: old muted, new plays on. The letter x and Enter: old muted, new plays on. The characters 7, question mark, x and k: old muted, new plays on. 7, then wet off and Enter: both play on, so you have to type the command again. The line wet off and Enter: the old one doesn't know it and plays on, the new one is muted, as asked. Both versions were run on a computer.](../images/stray_letter_or_whole_line.svg)

The program now also asks for a [pull-up](glossary.md#pull-up) on the serial input, a weak resistor inside the ESP32 (the processor of the box) that holds the wire high when nobody sends anything. By the manual, this pin has it on from the start, so the whole lines are probably the real repair.

Then the box itself got a lone `x`, an `x` with Enter and 8,000 random characters, sent from a computer. The status line still said that the echo was on, and the program counted no gaps in the sound. After power-on the echo is there too, checked by ear.

## Why whole lines

A pull-up makes noise less likely, but it can't promise that no letter ever gets through. A whole line makes the letter harmless when it does.

How much safer is it? Let's say that every stray character is equally likely to be any of the 256 possible ones. Real noise isn't that even, so this is only a calculation to compare the two ways:

| | One letter | Whole line |
|---|---|---|
| What noise has to hit | `x`, 1 of 256 | 7 characters in the right order, alone in their line, and its end |
| Echo muted after 100 stray characters | about 27 % | practically never |

The price is small. You have to type more, and if noise comes just before your command, the line is spoiled. Then press Enter and type it again. A program that sends commands can send an empty line first.

I can also build the box without the serial port at all, and it sounds the same. That is the safest way for a finished box, but then the status line is gone too, and it was the status line that found this fault.

## Protect your own box

![The way from a loose serial wire to the sound, with a guard at each step. 1, the wire: take off a cable that has nothing at its other end. 2, the pin RX: a resistor to 3.3 volts, never to 5 volts, holds it high when nobody sends. The ESP32 has a weak one inside, about 45 kilohms, and a cable that leaves the board can get a second one outside, 10 kilohms. Connect it with the power off. 3, the console in the program: take only whole lines. 4, the mute: show it with a light, on the screen or in the log. My box has the resistor inside the ESP32, the whole lines and the log.](../images/stray_four_guards.svg)

1. **Take loose cables off.** A long wire with nothing at its other end picks up noise like an antenna. If you use a separate serial adapter, disconnect its wires at the box and not at the computer.
2. **Hold the input high.** Switch on the pull-up in the program. The first serial port of the classic ESP32 has it on after a reset. Other pins may not, [GPIO27](glossary.md#gpio) for example. If the cable leaves the board, you can help it: with the power off, add a resistor of about 10 kΩ from RX, the input pin, to 3.3 V. **Not to 5 V**, because that can damage the ESP32.
3. **Take only whole lines.** This matters most for commands that mute, erase or restart something. Short names are fine for commands that only print.
4. **Show the mute.** My box did say `wet=0`, but only to a computer that wasn't there, and nothing on the panel told me. A small light or a word on the screen would save you from repairing a healthy codec. My sampler has such [a message on its own screen](40-bug-that-hides-on-usb.md) for a failed save.

## Check it on your bench

### When your box is silent right now

Try this once while the box works, so that you don't lose the evidence later. When it is silent, don't restart it. Turn the mixer down first, since the sound can come back at full level.

1. Look for signs of life: a level meter, a clip light, the screen. If they react to sound, the input and the program work.
2. Connect the computer. **If the box has its own power supply, first check in the drawing of your board that USB may be connected at the same time.** If you aren't sure, don't do it. Let the program show the mute on a light instead, and wait for the next time.
3. Open the serial monitor. On many ESP32 boards this restarts the program. In PlatformIO these two lines in `platformio.ini` should prevent it:

   ```ini
   monitor_dtr = 0
   monitor_rts = 0
   ```

   The Arduino IDE does the same for the board called "ESP32 Dev Module" (checked in version 3.3.9 of the ESP32 package). If you see the messages from the start of the program, it has restarted, and you have to wait for the fault again.
4. Keep a sound going into the box and turn the effect up. Then read the state of every mute, and the highest number that goes to the codec. If your program doesn't print them, add both to its status line now, for the next time.

| What you see | Where to look |
|---|---|
| A mute is on | What can switch it on? Search the program for every place that does. |
| No mute, sound comes in, but only zeros go to the codec | The program, before the output |
| Real numbers go to the codec, and still silence | The codec, its settings, the amplifier or the cable |
| No status line at all | The program has stopped, or the port or its speed is wrong |

And when you think you have fixed it, repeat what caused the fault. Mine came often after switching the power on, but not always. So pressing reset was not a test, and one good start isn't enough. Switch it off and on many times.

### How much noise does a loose wire catch?

This test needs a spare board with the classic ESP32 (not an S3 or C3) and one jumper wire, about 20 cm long. The upload replaces the program on the board. The [program](#the-test-program) listens on the wire for 10 seconds without the pull-up, then for 10 seconds with it, and counts what it hears. It was compiled for the ESP32, but not run on a board.

1. Disconnect everything from the board, also headphones and speakers. Don't use an ESP32 Audio Kit for this, because there GPIO27 belongs to the sound.
2. With USB unplugged, put one end of the wire on GPIO27. Leave the other end in the air, where it can't touch anything.
3. Plug in USB, upload the program and open the serial monitor at 115200.
4. Move your hand close to the wire, or hold it by the plastic. **Don't touch the bare end**, because a spark from your finger can damage the pin.
5. Compare the two lines. With the pull-up there should be far fewer characters, or none. If both show 0, the wire didn't catch enough here to look like a character. Another place can be different. Many characters with "0 times x" are normal too, because one long dip makes a character, but never an `x`.
6. Type `x` and press Enter. Nothing should happen. Type `wet off` and press Enter, and it should say `echo OFF, by a command`. The monitor may not show what you type. If `wet off` does nothing, set the line ending in the serial monitor to New Line.

## Going deeper

### The test program

`LineReader` is the part to take into your own box. On a computer it gave the same answers as the one in DubVoxBox for 200 million characters.

```cpp
#include <Arduino.h>
#include <driver/gpio.h>

const int WIRE = 27;                       // the loose wire goes here

class LineReader {
 public:
  bool take(char c) {                      // true when a whole line is ready
    if (ended) { length = 0; tooLong = false; ended = false; }
    if (c == '\n' || c == '\r') return ended = true;
    if (length < sizeof(text)) text[length++] = c;
    else tooLong = true;
    return false;
  }
  bool is(const char* command) const {     // exactly this, nothing more
    return !tooLong && length == strlen(command)
        && memcmp(text, command, length) == 0;
  }
 private:
  char text[16];                           // longer than any command
  size_t length = 0;
  bool tooLong = false, ended = false;
};

LineReader typed;                          // from the computer
bool echoOn = true;

void readCommands() {
  while (Serial.available() > 0) {
    if (!typed.take(Serial.read())) continue;
    if (typed.is("wet off")) echoOn = false;
    else if (typed.is("wet on")) echoOn = true;
    else continue;
    Serial.printf("echo %s, by a command\n", echoOn ? "on" : "OFF");
  }
}

void listen(const char* name, gpio_pull_mode_t pull) {
  gpio_set_pull_mode((gpio_num_t)WIRE, pull);
  LineReader noise;
  int characters = 0, letters = 0, lines = 0;
  delay(100);
  while (Serial1.available() > 0) Serial1.read();
  uint32_t start = millis();
  while (millis() - start < 10000) {
    readCommands();
    while (Serial1.available() > 0) {
      char c = Serial1.read();
      characters++;
      if (c == 'x') letters++;
      if (noise.take(c) && noise.is("wet off")) lines++;
    }
    delay(1);
  }
  Serial.printf("%s: %d characters, %d times x, %d times wet off\n",
                name, characters, letters, lines);
}

void setup() {
  Serial.begin(115200);
  Serial1.begin(115200, SERIAL_8N1, WIRE, -1);   // only listens
}

void loop() {
  listen("loose  ", GPIO_FLOATING);
  listen("pull-up", GPIO_PULLUP_ONLY);
}
```

A few things are easy to miss:

- **A line that is too long is thrown away whole.** If you emptied the buffer and started again in the middle, the end of a long run of noise could become a command.
- **Both ends of a line count**, `\n` and `\r`, because serial monitors send different ones.
- **Compare the length too.** Noise often contains the character 0, and there a normal C text ends. `strcmp` would take `wet off`, a 0 and any rubbish after it for a good command.
- **Say who did it.** "Echo OFF, by a command" is more useful in a log than "echo OFF".

### Count what comes in

When I type `status`, my box also shows how many characters have come in on the serial port since the start. What I type is in that number too: `status` and Enter are seven characters, or eight if the monitor ends a line with two. If it grows by more than you typed, something else is on the wire.

### The numbers

At 115200 baud one bit takes 8.7 µs. A character is a start bit (low), 8 bits with the lowest first, and a stop bit (high). `x` is 0x78, so the wire is low for 4 bits, high for 4, low for 1 and high again. One dip on its own can give only 0xFF, 0xFE, 0xFC and so on down to 0x00, and none of them is a letter.

In the old program `w` switched the echo back on, so the last `x` or `w` decided. After *n* random characters the chance of a mute is ½ · (1 − (254/256)ⁿ). It never goes above one half, however long the noise lasts.

## Where this comes from

All in the public [DubVoxBox](https://github.com/jakubthedeveloper/DubVoxBox) repository:

- [The silent wet path after a power-on](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/device/stage-2.md#the-silent-wet-path-after-a-power-on), what was found and tested on the box
- [The commit with whole lines and the pull-up](https://github.com/jakubthedeveloper/DubVoxBox/commit/01bcfc5abc38602bc5b2217d0f7fbf6fef428b44)
- [`console_command.cpp`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/lib/fx_device/src/device/console_command.cpp), the reader of lines, and [its tests](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/test/test_device/test_console_command.cpp)
- [The guide to the serial console](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/console.md), with the build without it
- [Platform facts](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/platform/FACTS.md), the BOOT button and the serial input of the Audio Kit

And from Espressif:

- [ESP32 Technical Reference Manual](https://documentation.espressif.com/esp32_technical_reference_manual_en.pdf), table 6.10-1, the state of every pin after a reset

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If you found the mute before you repaired a healthy codec, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/39-one-stray-letter.md>
