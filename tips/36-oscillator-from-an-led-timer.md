# Can a timer made for LEDs play in tune?

> **In short:** The [ESP32](glossary.md#esp32) has timers for dimming lights, and the same timer can play a square wave on a pin while the program does something else. The usual functions take only whole hertz, and even rounded to the nearest one, low notes are up to 31 cents off, almost a third of a [semitone](glossary.md#semitone). When the program sets the timer's divider directly, every key of a piano is within 0.7 cents (all calculated). The pin gives one kind of wave at one loudness, so the filter and the volume have to come after it.

## The question

My small synthesizer plays one note at a time from a keyboard, over [a MIDI input without a shared ground](25-midi-in-without-a-shared-ground.md). It needs two *oscillators*, the parts that make the raw tone, and the second one should be slightly off from the first, because that makes the sound wider. Everything after them is analog.

Inside is an ESP32, a small processor. It has a part called *LEDC*, the LED controller, and its maker says that it is "primarily designed to control the intensity of LEDs". Can it be an oscillator?

## How a light timer plays a note

To dim an LED, the timer switches it on and off so fast that you don't see the flicker. The longer it is on in each round, the brighter it looks. If you slow the rounds down to a speed that you can hear and connect a loudspeaker with an amplifier instead of the LED, the same switching is a square wave.

![A clock of 80,000,000 ticks a second goes to a divider set to 118.504, then to a counter that counts from 0 to 4095 and starts again, then to the pin. The pin is at 3.3 volts for the first half of the count and at 0 volts for the second half. One round takes 6.07 milliseconds, which is 164.81 hertz, the note E3. Below, three rounds: the counter rises like a ramp and falls back to 0, and the pin makes a square wave. The divider sets the pitch. A narrower "on" part makes an LED darker, and in a note it changes the tone color but not the pitch. Calculated.](../images/ledc_one_timer_light_or_note.svg)

The program only sets the divider when a note begins. After that the timer runs by itself, and the note goes on even while the program reads the keyboard. There are no blocks of sound to finish in time, so the [audio deadline](27-audio-deadline.md) that my echo box has to meet doesn't exist here.

## The trap: whole hertz

The functions that set the speed of this timer, `ledc_set_freq()` and Arduino's `tone()`, take a whole number of hertz. For a light that is more than enough. But E3 is 164.81 Hz, and A0, the lowest key of a piano, is 27.5 Hz.

The decimals are not even rounded, they are dropped. B0 is 30.87 Hz, and if you give these functions 30.87, they play 30, which is 49 cents flat. Arduino's `ledcWriteNote()`, made for notes, does this too.

One hertz is a big step at the bottom of the keyboard and a tiny one at the top. So even with the nearest whole hertz a melody would sound fine, and the bass under it would be out of tune, each note by a different amount.

![Bars for the 88 keys of a piano, in cents, hundredths of a semitone. Gray, rounded to the nearest whole hertz: the lowest key, A0, is 31 cents off, C1 16 cents and E2, the low string of a guitar, 8.6 cents. Above C sharp 3 no key is more than 5 cents off, and keys such as A1 with exactly 55 hertz are right. Blue, the divider set directly: no key is more than 0.7 cents off, so the line stays at the bottom. A dotted line marks 7 cents, the distance between my two oscillators. Sharp or flat is not shown. Calculated for the classic ESP32 with a counter of 4096.](../images/ledc_cents_over_the_keyboard.svg)

It would also spoil the second oscillator. I set it 7 cents above the first one, and on E3 that is only 0.67 Hz. In whole hertz there is nothing between "the same" and "too much".

## What worked

The timer itself is much finer than its functions. The divider doesn't have to be a whole number, because it moves in steps of 1/256. So my program calculates the divider from the exact pitch and writes it straight into the timer:

```text
divider = 80,000,000 / (pitch in hertz x 4096)
```

I play it from a keyboard, and the notes, the change to a new key while the old one is still held, and the pitch bend all work on the real device, checked by ear. The cents on this page are calculated. With [the test below](#check-it-on-your-bench) you can check them on a tuner.

### Low notes or exact high notes

My first version counted to 1024 in each round. The divider can't go above 1024, so the lowest note was about 76 Hz. That was enough for a short test melody, but not for a bass line. With a longer count each round takes longer, and the same divider reaches lower.

The price is at the other end. A high note then needs a small divider, and for a small number a step of 1/256 is a bigger jump.

| The timer counts to | Lowest pitch | Largest error, up to C8 |
|---|---|---|
| 1024, my first version | 76.3 Hz | 0.1 cents |
| **4096, what I use** | 19.1 Hz | 0.7 cents |
| 16384 | 4.8 Hz | 2.2 cents |

All three rows are calculated, and the error counts only the keys that each version can reach. 4096 covers the whole piano, and up to C7 it stays within 0.3 cents.

## What it sounds like, and what it can't do

A square wave is bright and a bit hollow. It holds the note itself and a row of higher tones, but only every other one. If the pin is on for a shorter part of each round, the missing tones appear and the sound gets thinner and more nasal.

![Left the voltage at the pin, right the tones inside the wave, where tone 1 is the note itself. Above, the pin is on for half of the time: only tones 1, 3, 5, 7 and 9 are there, each weaker than the one before. Below, it is on for a quarter of the time: tone 2 is there too, about 70% as strong as tone 1, and only 4 and 8 are missing. The note is the same in both. Calculated for a perfect square wave, before any filter.](../images/ledc_width_and_color.svg)

In my synthesizer a controller sets this width for the second oscillator, and the modulation wheel makes it sway five times a second. It's the brightness of the LED, used as a tone color.

The rest is up to the parts after the pin:

- **No other shape.** The pin knows only on and off, so there is no soft wave. A filter after it can take the high tones away.
- **No loudness.** A soft and a hard key press give the same wave. A note that swells or fades needs an analog volume that the program can control.
- **Hard edges.** Each note starts and stops in one step, and that can be heard as [a click](04-clicks-at-the-edges.md).
- **One pitch for each timer.** The classic ESP32 has eight of them. My two oscillators need two, because they never have quite the same pitch.

## From the pin to a mixer

The wave at the pin is not ready for a mixer. It goes from 0 to 3.3 V, so it swings around 1.65 V and not around zero, and it is stronger than [line level](glossary.md#line-level).

![Circuit. GPIO18 and GPIO19 of the ESP32 go through 10 kilohms each to one common point, where the two waves are mixed and swing around 1.65 volts when both play. From there a capacitor of 4.7 microfarads, plus on the side of the pins, goes to the upper end of a 100 kilohm potentiometer, VOLUME. Its lower end is on ground. After the capacitor the wave swings around 0 volts. The middle lug goes to the tip of the output jack and to a line input. The sleeve goes to ground and to GND of the ESP32. Start with VOLUME all the way down, because at the top it gives up to 3.3 volts from top to bottom, more than line level. Never connect headphones or a loudspeaker straight to a pin. Only for a line input, not for a microphone input, where phantom power of 48 volts could be on.](../images/ledc_pin_to_mixer.svg)

The two resistors mix the oscillators and keep the pins from pushing against each other. The [capacitor](glossary.md#capacitor) lets the wave through and stops the steady 1.65 V, which is [the same job it has on my microphone board](11-board-between-microphone-and-esp32.md#how-the-sound-gets-up-and-down-again). The knob brings the level down.

**Never connect headphones or a loudspeaker straight to a pin.** They ask for far more current than a pin is made for, and the full wave can be very loud. Listen through the mixer or an amplifier.

## Why this way

**Why not calculate the sound, as in my other boxes?** That would give any wave I like, but it needs a good converter from numbers to sound, because the two inside a classic ESP32 have only 8 bits, and 44,100 numbers a second, always on time. I want to shape the sound with analog parts after the pins, so square waves are enough, and for them a timer will do.

There is one more advantage at high notes. A calculated wave can change only 44,100 times a second, and the edges of a square rarely fall on such a moment, which adds false tones unless the program works against it. The timer isn't tied to these moments.

**The price** is that I go around the official functions. Espressif has none for a divider with a fraction in its newest version, so an update could break my code.

## Check it on your bench

The program in [Going deeper](#the-test-program) plays E2, the lowest string of a guitar, in whole hertz and then exactly. It is for a classic ESP32, not for an S2, S3 or C3. It compiles, but it was not run on a board.

You need two 10 kΩ resistors, a 4.7 µF capacitor, a 100 kΩ potentiometer, a jack, a multimeter and a guitar tuner or a tuner app. Make sure first that [GPIO18 and GPIO19 are free](26-pin-already-taken.md) on your board.

1. Load the program with nothing connected to the pins. Open the serial monitor at 115200, and it says what is playing.
2. Unplug USB and build the circuit from the drawing, without the mixer. Turn VOLUME all the way up, only for the measurement.
3. Plug USB in again. Set the multimeter to DC volts, with the black probe on GND. It shows the average of a fast wave. Calculated:

   | Red probe on | During 1 and 2 | During 3 | In the silence |
   |---|---|---|---|
   | GPIO18 | about 1.65 V | about 1.65 V | 0 V |
   | The point where the resistors meet | about 0.8 V | about 1.65 V | 0 V |
   | The tip of the output jack | 0 V | 0 V | 0 V |

   The tip may move for a few seconds after each change, because the capacitor has to settle. **If it stays away from 0 V, don't connect the mixer.** Check the capacitor and which way its plus points.
4. Unplug USB. Turn VOLUME and the mixer channel all the way down and take off your headphones. Connect the jack to a **line input** and check that [phantom power](glossary.md#phantom-power) (48 V for microphones) is off.
5. Plug USB in and wait until the serial monitor says 1 or 2. Only then bring both up slowly, and stay low, because a square wave is piercing and part 3 gets up to twice as strong. Never turn up during the silence.
6. Hold the tuner near the loudspeaker and watch it during 1 and 2. Then listen to 3.
7. Turn both down before you unplug anything.

By calculation, this is what you should get:

| What you see or hear | What it means |
|---|---|
| 1 is about 9 cents flat, 2 is in the middle | Whole hertz are the problem, and the exact divider cures it. |
| 1 and 2 are the same | The tuner may be too coarse. Listen to 3, which doesn't need it. |
| During 3 the tone swells and almost disappears, about every two and a half seconds | The two pins are 0.4 Hz apart, the error of whole hertz. |
| During 3 it is steady | Only GPIO18 gets through. Check GPIO19 and its resistor. |
| A hum that stays in the silence | Probably [a ground loop](06-ground-loop-with-the-mixer.md) through the USB cable. Try a power bank. |

## Going deeper

### The test program

```cpp
#include <Arduino.h>
#include <driver/ledc.h>
#include <hal/ledc_ll.h>

const int BITS = 12;                     // the timer counts to 4096
const double E2 = 82.407;                // the lowest string of a guitar

void setup() {
  Serial.begin(115200);
  const int pins[2] = {18, 19};
  for (int i = 0; i < 2; i++) {          // one timer, one channel, one pin
    ledc_timer_config_t timer = {};
    timer.speed_mode = LEDC_HIGH_SPEED_MODE;
    timer.duty_resolution = (ledc_timer_bit_t)BITS;
    timer.timer_num = (ledc_timer_t)i;
    timer.freq_hz = 440;                 // only to start with
    timer.clk_cfg = LEDC_USE_APB_CLK;    // 80 MHz
    ledc_timer_config(&timer);

    ledc_channel_config_t channel = {};
    channel.speed_mode = LEDC_HIGH_SPEED_MODE;
    channel.channel = (ledc_channel_t)i;
    channel.timer_sel = (ledc_timer_t)i;
    channel.gpio_num = pins[i];
    channel.duty = 0;                    // silent, the pin stays at 0 V
    ledc_channel_config(&channel);
  }
}

void wholeHertz(int i, uint32_t hertz) {
  ledc_set_freq(LEDC_HIGH_SPEED_MODE, (ledc_timer_t)i, hertz);
}

void exactPitch(int i, double hertz) {   // 19.1 Hz to 19.5 kHz
  uint32_t divider = lround(80000000.0 * 256 / (hertz * (1 << BITS)));
  ledc_ll_set_clock_divider(&LEDC, LEDC_HIGH_SPEED_MODE, (ledc_timer_t)i, divider);
}

void sound(int i, bool on) {             // half of 4096 is an even square wave
  ledc_set_duty(LEDC_HIGH_SPEED_MODE, (ledc_channel_t)i, on ? 2048 : 0);
  ledc_update_duty(LEDC_HIGH_SPEED_MODE, (ledc_channel_t)i);
}

void loop() {
  Serial.println("1: whole hertz, 82");
  wholeHertz(0, 82);
  sound(0, true);
  delay(8000);

  Serial.println("2: exact, 82.407");
  exactPitch(0, E2);
  delay(8000);

  Serial.println("3: both together");
  wholeHertz(0, 82);
  exactPitch(1, E2);
  sound(1, true);
  delay(10000);

  Serial.println("silence");
  sound(0, false);
  sound(1, false);
  delay(4000);
}
```

It was compiled with Arduino-ESP32 3.3.9. `ledc_ll_set_clock_divider` takes the divider in steps of 1/256, so 118.504 is written as 30337. If you change the pitch, stay between 19.1 Hz and 19.5 kHz, because the program doesn't check it.

### The numbers

**The formula.** The register holds 10 bits for the whole part and 8 for the fraction, so the largest divider is just under 1024.

```text
steps = round(80,000,000 x 256 / (pitch x 4096))
real pitch = 80,000,000 x 256 / (steps x 4096)
```

For E3 the steps are 30337 and the real pitch is 0.015 cents too high. For C8 they are only 1194. One step there is 1.45 cents, so rounding can miss by 0.73, and it misses by 0.66.

**How a divider can have a fraction.** It can't cut a tick in pieces. With 118.504 it waits 118 ticks for some counts and 119 for others, spread evenly, so that the average is right. The pattern repeats every 256 counts, and a round of 4096 holds it exactly 16 times, so every round is equally long.

**The clock.** All of it comes from the crystal on the module. Espressif asks for one within 10 millionths, and that is 0.02 cents, so the rounding matters more. The 80 MHz must not change while you play, so the power saving that slows the processor down is off in my synthesizer.

### Two things to know about the timer

**A new pitch waits for the end of the round.** The manual says that the timer takes a new divider only when the counter starts again. After A0 that is up to 36 ms, and the timer keeps counting in the silence between notes. When Espressif's own driver sets up a timer, it restarts the counter after it writes the divider, and my program does the same when a note starts from silence:

```cpp
ledc_ll_timer_rst(&LEDC, LEDC_HIGH_SPEED_MODE, timer);
```

While a note is sounding it doesn't, because a restart would cut the wave in the middle.

**Which function sets the fraction.** Up to version 5 of Espressif's software (ESP-IDF) there was `ledc_timer_set()`. Version 6 removed it. `ledc_ll_set_clock_divider()` works in the version that I use, a development version of 6.1, but it belongs to the inner layer of the driver, and that can change without notice. So keep it in one place in your code.

## Where this comes from

The synthesizer is not public. These documents are:

- [ESP32 Technical Reference Manual](https://documentation.espressif.com/esp32_technical_reference_manual_en.pdf), chapter 28, LED PWM Controller: the divider with its fraction, the counter, the eight timers, and when a new divider starts to work
- [LED Control in the ESP-IDF Programming Guide](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/ledc.html): what it was made for, and the functions with whole hertz
- [Changes in ESP-IDF 6.0](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/migration-guides/release-6.x/6.0/peripherals.html): the removed `ledc_timer_set()`
- [ESP32 datasheet](https://documentation.espressif.com/esp32_datasheet_en.pdf), the voltage and the current of a pin (section 5.3), and the two 8-bit converters
- [ESP32 Hardware Design Guidelines](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32/schematic-checklist.html): the accuracy of the crystal

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If your ESP32 now plays its low notes in tune, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/36-oscillator-from-an-led-timer.md>
