# When silence costs more than sound

> **In short:** The numbers of a fading echo or reverb never quite reach zero. They get stuck at values so tiny that some processors need many times longer for them, and then the sound can break up just when only the echo is left. On a computer, a second of fading reverb took 15 to 17 times as much work as a second of voice. Whether the [ESP32](glossary.md#esp32) slows down too was not measured, and a program below shows it on your board. I now round every stored number below −300 dB to zero, which costs little and lets each tail end in real silence.

## What I saw

DubVoxBox, my echo and reverb box for voice and melodica, is built on an ESP32, but its effect [also runs on a computer](43-listen-before-you-flash.md). There a test program plays sounds through it and measures how long the work takes.

One test plays a voice for two seconds and then nothing for thirty, so only the reverb fades. The part where nothing was left to hear took the most work.

![Time that a computer needs for each second of a fading reverb, compared with a steady voice. Without rounding it takes about 2.6 times as long from the second second on, because the filters are stuck at tiny numbers, and about 17 times as long from second 24 on, when the reverb is stuck too. With tiny numbers rounded to zero it takes about 1.2 times as long all the way, like a voice with the rounding. From second 4 on the sound is too quiet for a 16-bit output, which is calculated. Measured on a computer with an early version of the effect, not on the ESP32.](../images/tiny_time_of_the_tail.svg)

My computer is so fast that even this would not make a gap in the sound. A small processor doesn't have that much room. On my ESP32 a steady tone takes about 65 % of [the time it has for each piece of sound](27-audio-deadline.md), so if a tail took twice as long there, the sound would break up. It would happen in the quiet after a phrase, when only the reverb should be left.

## What was going on

A fading echo is a multiplication that repeats. With [feedback](glossary.md#feedback) (the part of the echo that goes back in) at 0.7, each repeat is 0.7 of the one before. On paper it gets smaller forever and never becomes zero.

My effect keeps the sound as `float`, the usual number with a decimal point in a program. A float can be very small, but not endlessly. Near its end it can only move in whole steps, like a staircase, and the last step is a trap:

![An echo at the very end of its life, counted in the smallest steps that a float has, about 1.4e-45 each. Nine steps become 6, 4, 3, 2 and 1. Then 0.7 of one step is rounded back to one step, and the echo repeats it forever. Calculated.](../images/tiny_smallest_step.svg)

The numbers on this staircase are called *denormals* or *subnormals*. They are stored in a different way from other floats, and many processors handle them in a slow, special way. In my test the filters got stuck there first, about a second after the voice, because a filter also makes each new number from the last one, 44,100 times a second. The reverb followed at second 23.

Real silence is different. When everything was exactly zero, the same test took no longer than with a voice.

## Does it concern the ESP32?

There are two questions here, and the answers are not the same.

| | My computer | ESP32 |
|---|---|---|
| Can a tail get stuck above zero? | Yes, measured | It should, by the manual of its processor family |
| Are the tiny numbers slow? | Yes, 15 to 17 times | Not measured. [The program below](#check-it-on-your-bench) shows it on your board |
| How long does a tail take with the rounding? | About as long as a voice with the same rounding (measured) | About as long as a steady tone: 65 % of the time it has (measured) |

The manual says that these processors calculate with denormals by the usual rules, and it lists no setting for skipping them. So a tail should stop on the same last step there.

If your ESP32 needs almost as much time for silence as for sound, denormals are not the reason. An effect does nearly the same work for every number, also for a zero, and [my box does that too](27-audio-deadline.md#what-i-tried).

## What worked

One small function looks at each number before it is stored, and stores zero if the number is tiny:

```cpp
float roundTiny(float x) {
  return fabsf(x) < 1e-15f ? 0.0f : x;    // 1e-15 is −300 dB
}
```

`1e-15` is how a program writes 0.000000000000001, where 1 is the loudest sound. What matters is the place of the function. Everything that is stored and used again for the next sound has to go through it:

![An echo and a filter with one stored number, simplified. In the echo, the new sound and 0.7 of the old repeat are added. A result below 1e-15 is stored as 0, any other is stored as it is. The echo memory gives the output and the repeat that goes back to the start. In the filter, the new result is checked in the same way before it is stored and used in the next mix.](../images/tiny_where_to_round.svg)

The output needs no rounding of its own. When the memory holds zeros, zeros come out. But rounding only the output would not help, because the tiny numbers would still go around inside.

On the computer the tail now takes the same time as the voice with the same rounding, and in this test the output was exactly zero about 10 seconds after the voice stopped.

## Why this way

The rounding does two separate things. It saves time, but only on a processor that is slow with denormals. And it makes the tail really end, on any processor that keeps denormals.

You won't hear that second part, but it makes the box easier to test. A program on the computer sets the controls to every combination of their two ends, 256 in all. It stops the sound, turns FEEDBACK down and checks that the output becomes exactly zero. That is a yes or a no, and nobody has to decide how quiet is quiet enough.

**Why −300 dB.** The limit has to be far below everything you can hear, and far enough above the denormals that one more multiplication doesn't land there:

![A ruler of levels from 0 dB, the loudest sound, down to minus 897 dB. The smallest step of 16-bit sound is at minus 90 dB. Everything below minus 300 dB, 1e-15, becomes zero. The denormals that cause the trouble begin only at minus 759 dB, 1.2e-38, and the ruler ends with the last one at minus 897 dB, 1.4e-45. Calculated.](../images/tiny_how_far_down.svg)

**Why not a switch in the processor.** Many computer processors have a setting that treats denormals as zero. The manual of the ESP32's processor family lists none, and I want the rounding to work the same in both places, because the effect is tested on the computer first. A line of code does that.

**The price.** The check runs for every number, also when the music is loud. On the computer it made ordinary sound 5 to 20 % slower, depending on the sound and the run. For the ESP32 it was only estimated, at about 3 % of the time.

## Check it on your bench

This program is a small echo without any sound. It measures the time for one number while the echo is loud and again when it has faded, first without the rounding and then with it. It runs on a computer and compiles for the ESP32, but it was not run on a board.

```cpp
#include <math.h>
#include <stdio.h>

#ifdef ARDUINO
#include <Arduino.h>
#define PRINT Serial.printf
uint32_t ticks() { return ESP.getCycleCount(); }
#else
#include <chrono>
#include <cstdint>
#define PRINT printf
uint32_t ticks() {                        // nanoseconds
  return std::chrono::steady_clock::now().time_since_epoch().count();
}
#endif

const int LENGTH = 1000;
const float FEEDBACK = 0.7f;
float echo[LENGTH];                       // the memory of a small echo

float roundTiny(float x) { return fabsf(x) < 1e-15f ? 0.0f : x; }

void repeatEcho(bool rounding) {          // the whole echo comes round once
  for (int i = 0; i < LENGTH; i++) {
    float again = echo[i] * FEEDBACK;
    echo[i] = rounding ? roundTiny(again) : again;
  }
}

float fastest(bool rounding, int repeats) {   // ticks for one number
  uint32_t best = 0xFFFFFFFF;
  for (int n = 0; n < repeats; n++) {
    uint32_t start = ticks();
    repeatEcho(rounding);
    uint32_t time = ticks() - start;
    if (time < best) best = time;
  }
  return (float)best / LENGTH;
}

void test(bool rounding) {
  for (int i = 0; i < LENGTH; i++) echo[i] = 1.0f;   // a loud sound
  float loud = fastest(rounding, 50);
  for (int n = 0; n < 350; n++) repeatEcho(rounding);  // it fades
  float tiny = fastest(rounding, 50);
  PRINT("%s rounding: loud %.2f, faded %.2f, left in memory %g\n",
        rounding ? "with" : "without", loud, tiny, echo[0]);
}

#ifdef ARDUINO
void setup() { Serial.begin(115200); }
void loop() {
  test(false);
  test(true);
  delay(3000);
}
#else
int main() {
  test(false);
  test(true);
}
#endif
```

1. **On a computer** with the GCC compiler, save it as `tiny.cpp`, then build and start it:

   ```
   g++ -O2 tiny.cpp -o tiny
   ./tiny
   ```

   On mine it prints this, in nanoseconds for one number:

   ```
   without rounding: loud 0.28, faded 12.48, left in memory 1.4013e-45
   with rounding: loud 0.27, faded 0.28, left in memory 0
   ```

   The difference is bigger here than in my reverb, because this program does almost nothing else.

2. **On the ESP32**, turn down the mixer or the headphones if the board is connected to them, because it may thump. Upload the program (it replaces the one on the board) and open the [serial monitor](glossary.md#serial-port) at 115200. Here the times are in clock ticks, so compare them only with each other.

What the first line, without the rounding, tells you:

- **"Faded" is much bigger than "loud".** Your processor is slow with denormals, and a long tail can cost you the time you need for the sound.
- **Both are about the same.** Denormals cost you nothing here. Then the rounding is only for a tail that ends.
- **"Left in memory" is not 0.** The tail is stuck. If it is 0, your processor or the settings of the compiler already turn tiny numbers into zero.

To check your own effect, count the time of the slowest [block](glossary.md#block) (a small packet of sound) as in [the program from the page on deadlines](27-audio-deadline.md#check-it-on-your-bench). Play something, stop, and keep watching for longer than you can hear the tail. A reverb that needs 2 seconds to fall by 60 dB reaches the denormals after about 25 seconds. An echo with feedback at 0.7 needs about 245 repeats (both calculated). If the time grows long after the sound has stopped, look for a stored number that isn't rounded.

## Going deeper

**What the manual says.** The ESP32 has an Xtensa LX6 processor with a unit for 32-bit floats. One manual covers the whole Xtensa family. The *Xtensa Instruction Set Architecture (ISA) Reference Manual*, section 4.3.11.2, says that it "includes IEEE754 signed-zero, infinity, quiet NaN, and sub-normal representations and processing rules". Section 4.3.11.3 describes the control register of the float unit (FCR). It has the rounding mode and switches for exceptions, and nothing that turns denormals into zero.

**Which feedback gets stuck.** Halving still reaches zero, because half of the last step is rounded down to 0. At 0.6 and 0.7 the echo stops at one step. At 0.97 it stops already at 16 steps, because each loss is then smaller than half a step. This was calculated on a computer with the normal rounding, to the nearest number.

**A filter with two stored numbers.** Some filters keep two numbers that work together, and the small one empties the big one. If the small one is rounded to zero too early, the big one drains very slowly. In a filter set to 20 Hz that takes about 30 seconds (calculated). So in my tone filter both become zero together, when the sum of their sizes is below the limit. If only one of them is a denormal, that one becomes zero alone:

```cpp
// a and b are the two new numbers of the filter
bool silent = fabsf(a) + fabsf(b) < 1e-15f;
storedA = (silent || fabsf(a) < 1.17549435e-38f) ? 0.0f : a;
storedB = (silent || fabsf(b) < 1.17549435e-38f) ? 0.0f : b;
```

**On a computer, leave out `-ffast-math`.** With this setting of the compiler the program above left 0 in memory also without the rounding, so a test built that way can't show you the problem.

**The numbers in the chart.** The project's own run before the change gave 370 nanoseconds for one [sample](glossary.md#sample) of the tail on average and 1,122 in the slowest second. With the rounding, the slowest second took 80. For the chart both versions ran again on one computer (an Intel Core i5-5300U), with a line added that prints each second. The slowest second took 1,111 without the rounding and 81 with it. The chart compares them with the voice without the rounding, which took 65.

## Where this comes from

All in the public [DubVoxBox](https://github.com/jakubthedeveloper/DubVoxBox) repository:

- [The task with the test on the computer](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tasks/T06-host-performance-check.md), which found the stuck tails
- [The task with the rounding](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tasks/T06a-exact-zero-tails.md) and [its commit](https://github.com/jakubthedeveloper/DubVoxBox/commit/2c310f475705932abe0c478e69ad474ad9807948)
- [`flush_to_zero.h`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/lib/fx_core/src/dsp/flush_to_zero.h), the function in my box, and [`svf.cpp`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/lib/fx_core/src/dsp/svf.cpp), the filter with two numbers
- [The test of all 256 combinations](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/test/test_panel/test_every_setting.cpp)
- [The times measured on the ESP32](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/device/stage-2.md)

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If your echoes now fade to a real zero, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/34-when-silence-costs-more.md>
