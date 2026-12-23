# A millisecond and a half to make the next sound

> **In short:** A program makes sound in short pieces, and each piece has to be ready before the one that is playing ends. My echo and reverb first needed up to 174 % of that time on the [ESP32](glossary.md#esp32), so the sound would have been full of holes. Compiler settings and a faster place for the busiest code brought the same test down to 93 %. Look at the slowest piece and not at the average, because one late piece can already be heard as a gap.

## The question

DubVoxBox is my delay and reverb box for voice and melodica, built on an ESP32 (a small processor board). The echo, the tone filter and the reverb are all calculated by the program, 44,100 times a second.

Can such a small processor keep up? This was one of the main risks in the project, and the test needs only the board and a USB cable. So it was done early, before the effect was connected to any sound.

## What a deadline is

The program doesn't make the numbers of the sound (samples) one at a time. It makes 64 of them, passes them on and starts the next 64. Such a packet is called a *block*, and mine lasts 1.45 milliseconds. While one block plays, the program has to make the next one. That is the deadline, and it comes 689 times a second.

A block that isn't ready leaves a hole. My box plays silence there. Another program may repeat an old piece of sound, as in [Stuttering when sounds overlap](30-stuttering-when-sounds-overlap.md). One hole is a click, and many in a row make the sound rough and broken. A simple tone can also come from [a timer inside the ESP32](36-oscillator-from-an-led-timer.md), which needs no blocks and has no deadline.

![Three time strips, one column is 1.45 milliseconds, the length of one block. When every block takes 65 percent of a column to make, each one is ready in time and there are no gaps. When every block takes 135 percent, there is a column of silence after two or three blocks, and in the long run about a quarter of the sound is missing. The third strip is an example with one spare block that waits: one block takes 129 percent and the others 92, the late block is covered and there are no gaps. Calculated examples, for a program that plays silence when a block is late.](../images/deadline_ready_or_late.svg)

The third strip shows why one late block is not always heard. Finished blocks can wait in line in a [buffer](glossary.md#buffer) and cover for a late one, as a few of them do in my box. But the sound then [comes out later](35-how-late-is-my-echo.md), and if every block is late, the line is soon empty.

## What I tried

A test program ran the whole effect without any sound hardware and timed every block. It played silence, a steady tone, loud noise with the feedback all the way up, and a long reverb tail. The hardest test was a tone while the TIME knob, which sets the distance between the repeats, jumped from one end to the other. The goal was 70 % for the slowest block, because the finished box has more to do than this test.

Silence was no rest for the processor. It took almost as long as the loud noise, because the program does nearly the same work for every sample, whatever it holds. On a computer the very end of a fading reverb took much longer than the sound itself, and [rounding tiny numbers to zero](34-when-silence-costs-more.md) stopped that.

![Bars of the time a block takes, as a percentage of the 1.45 milliseconds it has, for four builds. In each: the average and the slowest block with silence going in, and the slowest block with a steady tone while TIME jumps from end to end. 1, as it comes, -Os: 131, 133, 174. 2, for speed, -O2: 89, 91, 120. 3, files joined, -O2 and LTO, a trial: 68, 121, 149. 4, and in fast memory, -O2, LTO and IRAM: 62, 63, 93. Above 100 the block is late. Builds 2 and 3 use the new settings for the whole program, build 4 only for the sound code. Measured on the ESP32 with nothing else running.](../images/deadline_four_builds.svg)

**1. As it comes.** The *compiler* is the tool that turns the code into a program for the chip. For the ESP32 it was set to make the program small, not fast. Every block of every test was late.

**2. For speed.** One setting tells the compiler to prefer speed. It took away about a third of the time, and most tests were now under the line. When TIME jumped, some blocks were still late.

**3. Files joined.** The code is split into many files, and the compiler normally looks at one at a time. *LTO* (link-time optimization) lets it work on all of them together. The average got much better, but now some blocks were late even in silence. Most were quick, and a few took almost twice as long as the others.

**4. In fast memory.** The slow blocks came from the way the program reaches the processor. It lives in the [flash](glossary.md#flash) (the big storage chip), and my echo is so long that its sound lives in another chip, the PSRAM. Both go through the same small, fast memory, the *[cache](glossary.md#cache)*, and there they got in each other's way:

![Two drawings. Build 3, with -O2 and LTO: the program from the flash chip and the echo's sound from the PSRAM chip go through one cache of 32 kilobytes to the processor core. The echo pushes the program out of the cache, so it has to be fetched again. The slowest block takes 121 percent of its time. Build 4, with -O2, LTO and IRAM: the busy sound code is in IRAM and goes straight to the core, and the cache is left for the echo and the rest of the program. The slowest block takes 63 percent. Measured with silence going in and nothing else running.](../images/deadline_shared_cache.svg)

So the code that runs for every block moved to *IRAM*, a small fast memory inside the ESP32, which doesn't need the cache.

## What worked

With speed, LTO and IRAM together, the slowest block took 60 to 68 % in the ordinary tests. After a jump of TIME it took up to 93 %, for about 45 ms.

Only the sound code is built this way. The rest of the program doesn't have such a deadline, so it can stay small. The price is about 6 KB of the 128 KB of IRAM.

## Why this way

The settings don't change how the effect is calculated, only how fast. The other ways to save time were:

- **A simpler reverb.** The reverb alone takes 36 % of the time that a block has (measured), so there is a lot to win. But a simpler one sounds different. If I need more room, I would rather move the reverb to the second processor in the ESP32, [the one that reads the knobs](29-two-cores.md).
- **A smarter search in the echo.** After a jump of TIME the tape in my echo runs very fast past the playing head, and the program has to find the right place on it. A better search took 5 points off this test, but every other test got about 2 points worse. The search is only a small part of the extra work. Most of it is probably waiting for the memory outside, see [When the echo stops being calm](28-memory-for-echo-and-reverb.md#when-the-echo-stops-being-calm). A slower glide to the new time would make that easier, but it changes the sound. So I left the jump at 93 %.

The finished box also moves the sound to and from the audio chip (the [codec](glossary.md#codec)), and its slowest block took 94 %. Then I had to keep the ESP32 awake against a hum, and [it went to 105 %, and to 129 % while I turned TIME](01-hum-from-my-own-code.md#why-this-way). The finished blocks that wait in line cover for the late ones, and I heard no gaps. So measure again when your program is complete.

## Check it on your bench

This program measures how much of its time a block takes. It makes no sound and needs only an ESP32 board. After every 689 blocks, which is one second of sound, it adds 20 simple voices, until the slowest block is late. The first lines come quickly. It compiles for the ESP32, but it was not run on a board.

```cpp
#include <Arduino.h>

const float SAMPLE_RATE = 44100;
const int BLOCK = 64;                     // samples in one block

float sound[BLOCK], phase[1000];
int voices = 20;

void makeSound() {                        // test work: a pile of saw waves
  for (int i = 0; i < BLOCK; i++) {
    float sum = 0;
    for (int v = 0; v < voices; v++) {
      phase[v] += 0.002f + 0.0001f * v;
      if (phase[v] > 1) phase[v] -= 2;
      sum += phase[v];
    }
    sound[i] = sum / voices;
  }
}

uint32_t slowest = 0, blocks = 0;
uint64_t total = 0;

void setup() { Serial.begin(115200); }

void loop() {
  // In your own program: read or wait for the input here.
  uint32_t start = ESP.getCycleCount();
  makeSound();
  uint32_t cycles = ESP.getCycleCount() - start;
  // In your own program: hand the block over to the audio chip here.

  slowest = max(slowest, cycles);
  total += cycles;
  if (++blocks < 689) return;             // report after a second of sound

  float deadline = BLOCK * (getCpuFrequencyMhz() * 1e6f) / SAMPLE_RATE;
  Serial.printf("%d voices: average %.0f %%, slowest %.0f %%\n", voices,
                100.0f * (total / blocks) / deadline, 100.0f * slowest / deadline);
  if (slowest < deadline && voices < 1000) voices += 20;
  slowest = blocks = total = 0;
}
```

1. If the board is connected to a mixer or headphones, turn them down first, because it may thump. Upload the program (it replaces the one on the board) and open the serial monitor at 115200. When the number of voices stops growing, it has just gone past the most that fits.
2. Now build it for speed. In PlatformIO, add these two lines to your board's section of `platformio.ini`. More voices should fit.

   ```ini
   build_unflags = -Os
   build_flags = -O2
   ```

   If you already have a `build_flags` or `build_unflags` line, add to it instead of writing a second one.

   In the Arduino IDE, make this the first line of the sketch. It works only for the code in that file:

   ```cpp
   #pragma GCC optimize ("O2")
   ```

3. Move the counting to your own program and set `SAMPLE_RATE` and `BLOCK` to your values. Leave out `voices`, also where it is printed and where it grows. Start the clock after the waiting for the input, and stop it before you hand the block over, because the program can wait there too:

   ![An example program that waits for the input for 40 percent of each block and makes sound for 60 percent. Right: the clock starts after the waiting and stops when the sound is made, and shows 60 percent, the real load. Wrong: the clock starts before the waiting and shows about 100 percent, as long as the program keeps up.](../images/deadline_where_to_time.svg)

4. **Turn the mixer and the headphones down**, because the next step can get loud. Play something, turn every knob from end to end and switch on everything that the box can do. Write down the highest "slowest".
5. Take the counting out when you are done, because printing also takes time and can make a gap of its own.

What the numbers mean:

- **The average is above 100 %.** The program can't keep up, and no buffer will save it. A bigger block won't either, because it brings more time and just as much more work. Build for speed, or do less.
- **Only the slowest is above 100 %.** Finished blocks that wait in line may cover it. Find out what is special about the late blocks. If your sound lives in PSRAM, try IRAM for the busy code, as below.
- **Both are below 100 %.** Leave some room for what you will add later.

To learn what costs the most, take one effect out and measure again. The share of my reverb was found this way.

## Going deeper

**The deadline in clock ticks.** The ESP32 runs at 240 MHz here, so a block has `64 * 240,000,000 / 44,100 = 348,299` ticks. `ESP.getCycleCount()` reads the counter of the core it runs on. If your sound has its own task, pin that task to one core, or the start and the stop can come from two different counters.

**All the tests.** The slowest block, in percent of the deadline. Each test ran three times, and the first block after each start is left out.

| Test | 1. `-Os` | 2. `-O2` | 3. `-O2`, LTO | 4. `-O2`, LTO, IRAM |
|---|---|---|---|---|
| Silence | 133.4 | 91.1 | 121.0 | 63.2 |
| Steady tone | 136.8 | 93.1 | 122.5 | 64.7 |
| The same, no tape effect | 127.6 | 87.4 | 117.3 | 59.6 |
| Loud noise, full feedback | 140.7 | 96.1 | 124.9 | 67.8 |
| Reverb tail, 30 seconds | 135.2 | 92.6 | 122.7 | 64.9 |
| Steady tone, TIME jumps | 174.0 | 120.2 | 149.0 | 93.4 |

In build 2 the last test had 378 late blocks out of 20,670.

**IRAM for one function.** Put `IRAM_ATTR` before its name:

```cpp
void IRAM_ATTR makeSound() {
```

The functions that it calls stay where they were, so mark the busy ones too. Some come from ready-made libraries, such as division and `tanhf`, and in my box they are still in flash. The system uses the same 128 KB, so mark only what runs for every block. On my box IRAM was measured only together with LTO.

**LTO for the sound code only.** The sound code is a library of its own, in `lib/`, and a small script changes the settings for that library. This is its `library.json`:

```json
{
  "name": "sound",
  "version": "0.1.0",
  "build": { "extraScript": "fast_build.py" }
}
```

And `fast_build.py` next to it:

```python
Import("env")

if env.PioPlatform().name == "espressif32":
    env.ProcessUnFlags("-Os")
    env.Append(CCFLAGS=["-O2", "-flto"])
```

`platformio.ini` also has to let the last step of the build use LTO, which is switched off there:

```ini
build_unflags = -fno-lto
```

If you already have a `build_unflags` line, add to it, for example `build_unflags = -Os -fno-lto`. A second line with the same name is an error.

A small project with these settings was compiled with platform 55.03.39 from pioarduino (Arduino-ESP32 3.3.9). Run `pio run -v` and look at the line that compiles your file. It should have `-O2` and `-flto`, and no `-Os`.

LTO can also undo the work with IRAM. If it copies a marked function into a function that is in flash, the copy runs from flash. So the project has a script that looks into the finished program and stops the build when the busy code is not in IRAM.

**Counting the gaps.** The write function of the ESP32's sound driver doesn't tell you about a late block. The driver can call a function of yours when no new block came in time (`on_send_q_ovf`), and my box counts those calls. This is how I know that the late blocks made no gaps.

## Where this comes from

All in the public [DubVoxBox](https://github.com/jakubthedeveloper/DubVoxBox) repository:

- [The results of every test](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/device/stage-2.md)
- [The task with the test program](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tasks/D02-device-cpu-bench.md) and [its code](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tools/device_bench/main.cpp)
- [The task with the fast build and IRAM](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tasks/D03a-fast-build-and-hot-code-in-iram.md), with the trial of LTO alone
- [`esp32_fast_build.py`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/lib/fx_core/esp32_fast_build.py), the settings of the sound code, and [`hot_code_check.sh`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tools/hot_code_check.sh), the check for IRAM
- [The device plan](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/DEVICE_PLAN.md), task D3, with the options I rejected and the share of the reverb

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If your sound is ready in time now, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/27-audio-deadline.md>
