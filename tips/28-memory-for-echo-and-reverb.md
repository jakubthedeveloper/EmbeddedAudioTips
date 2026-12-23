# Which memory for the echo, which for the reverb?

> **In short:** An echo needs a lot of memory but reads it in one place, so it can live in the large, slow memory outside the ESP32. My reverb needs a quarter as much but reads it in 26 places for every [sample](glossary.md#sample), so the small, fast memory inside suits it better. Say in the program which memory you want, and then check where each piece really landed, because by default the big ones go outside.

## The question

DubVoxBox is my delay and reverb box for voice and melodica, built on an ESP32 (a small processor board). An echo can only repeat what it remembers, so the last second and a half of my voice has to be stored somewhere. The reverb has to remember the sound too.

The ESP32 on my board has two kinds of memory for this. One is inside the chip, fast and small. The other is a separate chip next to it, called *PSRAM*, large and slow. Not every ESP32 board has it.

So which effect goes where?

## What each effect asks for

**An echo** works like a loop of tape. One head records the voice, another one plays it a moment later, and the TIME knob sets how much later. The tape is long, but there are only two places on it where something happens.

**A reverb** has to sound like a great many reflections. Mine makes them from twelve short echoes of different lengths that feed each other, and it listens to them in many places at once. Its tape is shorter, but it's covered with heads.

![Two strips of memory drawn to the same scale. The echo of up to 1.5 seconds is one long strip with one place where the voice is written and one where it is read, here 750 ms later. The TIME knob moves the reading place. The reverb is twelve short strips, 0.76 seconds together, the longest 150 ms and the first four only 4 to 13 ms. It has 26 reading places and 12 writing places. Every place is used once for every sample, 44,100 times a second. Further right is older sound. My echo has a second strip like this for the tape positions, not drawn here. From the lengths in my program.](../images/memory_one_head_or_many.svg)

## Why slow memory suits an echo better than a reverb

The processor doesn't go outside for every single number. It brings a small packet of 32 bytes, which is eight samples in my program, and keeps it in a *cache*, a small fast store inside the chip. An echo reads its samples in order, so one trip gives it the next seven for free.

This helps the reverb much less, because most of its places need a packet of their own. Put outside, my reverb would need about six times as many packets as the echo does (calculated).

The size decides too. My echo is too big to fit inside, and the reverb is not. The reverb is also the most expensive effect in the box: even in the fast memory it takes 36 % of the time that the processor has for each [block](glossary.md#block) of sound (measured), so any waiting would come on top of that.

## How I divided it

![Two memories, in bytes, measured when my program starts. Outside, in the PSRAM chip, the program can use 4,194,304 bytes. The echo takes 267,284 for its sound and the same again for its tape positions, and the rest is free. Inside the ESP32 267,608 bytes are free, about sixteen times less. The reverb takes 68,584 and 64,980 bytes in two pieces, and 132,432 stay free for everything else. The busy part of the sound code has a room of its own inside, which is not in the picture. The chip outside has 8 MB, and the ESP32 sees 4 MB of it at a time, from the data sheets.](../images/memory_who_lives_where.svg)

The echo takes twice what its sound needs. When I turn TIME, the repeats bend in pitch [like on a tape machine](33-delay-time-like-a-tape-machine.md), and for that the program also remembers where on the tape each sample was recorded.

The third thing that wants the fast memory is the code itself. A program normally runs from the [flash](glossary.md#flash), another chip outside, and goes through the same cache as the echo. The echo kept pushing it out, so the part that makes the sound is inside too. How much that costs is in [A millisecond and a half to make the next sound](27-audio-deadline.md).

The rule works for a sampler as well. Samplotron, my sampler, keeps as many of its recordings outside as fit, and each one is read in order, like an echo. The ones that don't fit [play from the card](37-long-samples-from-a-slow-card.md).

## When the echo stops being calm

The echo is an easy guest only as long as it reads slowly. When I turn TIME from 1.5 seconds down to 50 ms, the tape speeds up and runs past the playing head more than twenty times faster than usual (calculated). Then one packet doesn't last for eight samples anymore.

![Two bars, the slowest block of sound in each test, as a part of the 1.45 ms it has. With TIME standing still the echo and the filters take 29.0 percent and the reverb 35.7, together 64.7. With TIME jumping between 50 ms and 1.5 s the echo and the filters take 56.5 percent and the reverb 36.9, together 93.4. The next block arrives at 100. Measured on the ESP32 of my box with only the effects running, with the reverb and without it. The part of the reverb is the difference. The slow blocks come for about 45 ms after a jump, and the average block takes about 63 percent in both tests.](../images/memory_echo_that_rushes.svg)

The reverb takes the same time in both tests. The rest takes almost twice as long in the slowest block, probably most of it waiting for the memory outside. The largest free piece inside is far too small for this echo, and a slower glide to the new time would change the sound, so I left it as it is.

If your echo has to jump around a lot, for example to play backwards at double speed or in many small grains, test it at its busiest moment, not at rest.

## Seconds into bytes

Memory for an echo is one multiplication:

seconds x samples per second x bytes per sample

For 1.5 seconds in my box it's 1.5 x 44,100 x 4 = **264,600 bytes**. My box really takes 1 % more, because the tape in my echo wavers a little and needs some spare length. Stereo takes twice as much.

![A chart of bytes against the length of an echo with one channel at 44,100 samples a second, for the sound alone, calculated. The echo in my box also stores a tape position for each sample, which doubles it. With 4 bytes per sample 1.5 seconds take 264,600 bytes. With 2 bytes they take 132,300. The largest free piece inside my ESP32 was 110,580 bytes (measured), enough for 0.63 seconds at 4 bytes or 1.25 at 2 bytes. With the reverb there it was 47,092 bytes, enough for 0.27 or 0.53 seconds. One beat at 120 BPM is 0.5 seconds. Outside, 4,192,124 free bytes would hold almost 24 seconds of sound at 4 bytes per sample.](../images/memory_seconds_to_bytes.svg)

So without the chip outside, my box couldn't have its 1.5 seconds at all. The echo would end at 0.63 seconds, or at 0.27 with the reverb inside too, about an eighth note at 120 BPM. This counts only the sound, and the tape positions in my echo need as much again.

If your board has no memory outside, store the echo with 2 bytes per sample instead of 4. It then fits twice as long, and 2 bytes are still what a CD uses.

## Three traps

**The memory outside can be there and still be switched off.** The first time this program ran on the box, it stopped with an error, because it found no memory for the echo. The chip was fine. The setting for my type of board leaves it out of the program, until I add one line that says the board has it.

**Free memory is not one piece.** Inside, 267,608 bytes were free and the reverb needs 133,564, which looks like plenty. But the largest single piece was 110,580 bytes. My reverb is made of two halves that feed each other, so each half got a piece of its own. The program takes them right at the start, before anything else can cut the free space up.

**A big piece goes outside without telling you.** If an Arduino program asks for memory in the usual way, with `malloc` or `new`, and the memory outside is switched on, everything above 4,096 bytes goes there. That is fine for an echo. But a reverb created this way gets the slow memory, and the program doesn't say a word about it.

## Check it on your bench

You need only the board and a USB cable. The program below makes no sound, but **unplug headphones and speakers first**, because a board can make noise while it is being programmed.

1. **Switch the outside memory on.** In the Arduino IDE choose your board and set Tools > PSRAM to Enabled. In PlatformIO add `-DBOARD_HAS_PSRAM` to `build_flags`. Leave GPIO16 and GPIO17 free, because on a module with PSRAM the memory usually needs them, see [Is this pin of my ESP32 really free?](26-pin-already-taken.md)
2. **See how much you have.** Upload the program from "Going deeper" (it needs version 3 of Arduino-ESP32 and replaces the program on the board), open the [serial monitor](glossary.md#serial-port) at 115200 baud and press the reset button on the board. If "outside" says 0 bytes, the module has no such memory or the setting is missing. A module with 8 MB, like mine, shows 4,194,304.
3. **Look at the largest piece inside, not at the sum.** It's in the lines under "before", and it is the longest single strip you can have there. Compare it with your own multiplication.
4. **See where the pieces landed.** The echo should be outside. The first reverb asks for the fast memory and should be inside. The second one uses plain `malloc`, and with the outside memory switched on it should land outside. On a board without that memory the echo gets NOWHERE and both reverbs land inside, if there is room.
5. **Ask the same about your own program.** Copy `whereIs()` into it and print the answer for every large piece, once, after they are all created. If one says NOWHERE, make it shorter or cut it in two, and don't let the program play without it. Fill every piece with zeros before the first sound, because old values in it can play as a loud noise.

## Going deeper

**The test program.** It needs Arduino-ESP32 3.x and compiles with 3.3.9, with the outside memory switched on and without it. If the [compiler](glossary.md#compiler) can't find `esp_memory_utils.h`, your version is older. In PlatformIO, version 3 comes with the pioarduino platform. The program has not run on a board. DubVoxBox asks for its memory with the same calls and prints a similar report when it starts.

```cpp
#include <Arduino.h>
#include <esp_heap_caps.h>
#include <esp_memory_utils.h>

const uint32_t INSIDE = MALLOC_CAP_INTERNAL | MALLOC_CAP_8BIT;
const uint32_t OUTSIDE = MALLOC_CAP_SPIRAM;

const size_t ECHO_BYTES = 44100 * 3 / 2 * sizeof(float);  // 1.5 s of echo
const size_t REVERB_BYTES = 64000;                        // one piece of a reverb

float *echo, *carelessReverb, *reverb;

const char *whereIs(const void *address) {
  if (address == nullptr) return "NOWHERE";
  if (esp_ptr_external_ram(address)) return "outside";
  if (esp_ptr_internal(address)) return "inside";
  return "somewhere else";
}

void printFree(const char *name, uint32_t kind) {
  Serial.printf("%s: %u bytes in all, %u free, largest piece %u\n", name,
                (unsigned)heap_caps_get_total_size(kind),
                (unsigned)heap_caps_get_free_size(kind),
                (unsigned)heap_caps_get_largest_free_block(kind));
}

void setup() {
  Serial.begin(115200);
  delay(1000);
  Serial.println("before");
  printFree("inside ", INSIDE);
  printFree("outside", OUTSIDE);

  echo = (float *)heap_caps_malloc(ECHO_BYTES, OUTSIDE);
  reverb = (float *)heap_caps_malloc(REVERB_BYTES, INSIDE);
  carelessReverb = (float *)malloc(REVERB_BYTES);          // doesn't say where

  Serial.println("after");
  printFree("inside ", INSIDE);
  printFree("outside", OUTSIDE);
}

void loop() {
  Serial.printf("echo %s, reverb %s, reverb with malloc %s\n",
                whereIs(echo), whereIs(reverb), whereIs(carelessReverb));
  delay(2000);
}
```

**The addresses** tell you the same as `whereIs()`. On the ESP32, data outside is at 0x3F800000 to 0x3FBFFFFF and data inside at 0x3FFAE000 to 0x3FFFFFFF (data sheet and reference manual). In my box the echo is at 0x3F800884 and the first half of the reverb at 0x3FFC6218.

**Six times as many packets.** The echo touches four places for every sample: it writes and reads the sound, and it writes and reads the tape position. Each place needs a new packet every eight samples, so a block of 64 samples needs 4 x 8 = 32. The reverb touches 26 + 12 = 38 places. But each strip is a ring, and the place that reads its end lies right next to the place that writes, so these two use the same packets. That leaves 26 packets every eight samples, or 26 x 8 = 208 for a block. It can be a little less, because a few of the other reading places also follow close behind a writing place.

**The cache** has 32 KB for each of the two cores (reference manual). That is 8,192 samples of 4 bytes, about 0.19 seconds, so neither a long echo nor the whole reverb fits in it.

**The 26 places** are 14 that make the output, four in the short echoes at the input, and eight that keep the two halves going. Two of these eight move a little all the time and read between two samples, so the program reads 28 numbers in all.

**Where the fast memory goes.** The data sheet gives the ESP32 520 KB inside. The cache and the code take their part of it, and so do the system and the program's own variables. About half was free for the effects when my program started.

## Where this comes from

- DubVoxBox: [the measured addresses and sizes, section D1](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/device/stage-2.md), and [the test with and without the reverb, D3b](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/DEVICE_PLAN.md)
- DubVoxBox: [`core_memory.cpp`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/lib/fx_device_drivers/src/core_memory.cpp), which takes the memory, and [`plate_reverb.h`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/lib/fx_core/src/effects/plate_reverb.h), the reverb in two pieces
- DubVoxBox: [`fx_config.h`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/lib/fx_core/src/fx_config.h), the lengths of all the strips
- DubVoxBox: [platform facts](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/platform/FACTS.md) with the pages of the data sheets, and [the commit that switched the outside memory on](https://github.com/jakubthedeveloper/DubVoxBox/commit/d35db2a)
- Samplotron: [`sample_ram_manager.cpp`](https://github.com/jakubthedeveloper/Samplotron/blob/main/src/sample_ram_manager.cpp), the recordings outside

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If you now know where your echo and your reverb should live, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/28-memory-for-echo-and-reverb.md>
