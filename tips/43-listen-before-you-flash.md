# Listen before you flash: can I hear my program without the board?

> **In short:** Yes, if the part that makes the sound doesn't know that it runs on a board. Keep pins, chips and wires out of it, so that it only takes numbers and gives numbers back. Then the same code runs on a computer, where you can listen to it as a sound file, look at the wave and let tests check it. Time, noise and wires still have to be checked on the real [ESP32](glossary.md#esp32).

## The question

DubVoxBox is my delay and reverb box for voice and melodica, built on an ESP32 (a small processor board). To hear a change in its sound I would have to load the program into the board, connect a microphone, set the knobs and sing the same thing again, as evenly as I can. If it sounds wrong then, the reason can be in the program, in the audio chip (the [codec](glossary.md#codec), which turns sound into numbers and back) or in a wire.

Can I hear the program alone first?

In this box I could. I chose the character of the echo and the reverb by ear, from sound files, when the program on the ESP32 was still empty.

## Cut the sound code loose

For a program, sound is a row of numbers. An echo takes one number, remembers it and gives back an older one. It doesn't have to know if the number came from a microphone or from a file.

So the sound code gets everything from outside: the sound, the knob positions as numbers from 0 to 1, and also the memory for the echo. It never reads a pin and never talks to a chip. The code around it does that work, and there are two versions of it:

![Two rows with one block in the middle that belongs to both, the sound code: numbers in, numbers out, no pins, no chips, no files. On the ESP32 the numbers come from the input of the audio chip and from the knobs, and go to the output of the audio chip. On a computer the sound comes from a recording or from a note made by a program, and the knob positions from a text file. The result goes to a WAV file to listen to, a picture to look at and tests that say yes or no. The sound code is the same in both places.](../images/render_one_code_two_places.svg)

On the computer the knobs can move too. A line in the text file says, for example, that TIME goes from 0.7 to 0.2 in one second. My hand never makes the same turn twice, but the file does, so two versions of the code can be compared fairly.

If your program already mixes sound and hardware, you don't have to rewrite all of it. RudeBox, my drum synthesizer, has one function that reads the pad and one that sends the sound out. On the computer both are replaced. The first one gives made-up hits, and the second one collects the sound. The code between them stays the same.

## A file, a picture and a test

**A WAV file** (plain sound without compression) is for the ear. It answers the question that matters most: do I like it?

**A picture of the wave** is for the eye. It shows when a repeat comes, how long a tail lasts and if a sound is cut. You see five seconds of sound at once.

**A test** is a small program that asks one question and answers yes or no. Does the echo come after exactly 300 ms? Is the output really zero when the reverb is off? It asks again after every change, also when nobody thinks about the echo anymore.

Each of them is blind to something, so I use all three.

### What the ear found

The reverb had passed its tests for length, level and silence at the end. Then I listened to it with a recorded voice that counts. I liked the sound, but the "th" was a bit too strong in the reverb.

No test had asked about that. The program made files with the high tones cut in different ways, I listened, and a gentle cut at 6 kHz stayed.

![A recorded voice counting, at "three", twice, and only its reverb. Without a cut of the high tones and with the cut at 6 kHz, the outlines of the two waves over the first 1.5 seconds look almost the same. But the range of the "th", from 4 to 9 kHz, is 3.5 dB weaker with the cut, while the level of the whole sound differs by only 0.1 dB. This was with SPACE, the reverb knob, at maximum. Measured in two files made for this drawing with the reverb code of the box.](../images/render_same_wave_less_th.svg)

The picture wouldn't have helped either. Now a test checks that the cut really works: a tone of 8 kHz has to come out quieter by as much as the cut should take. If 6 kHz is the right place, only the ear can say.

### What a test found

It also works the other way round. A test found [a tiny corner in the wave](32-knob-without-zipper-noise.md#what-worked) when a knob jumps, at a level that was probably too quiet to hear. Another one goes through 256 combinations of the controls and checks that, once FEEDBACK is turned down, [every tail ends in real silence](34-when-silence-costs-more.md#why-this-way). Nobody would listen to all of that after every change.

| | Good at | Blind to |
|---|---|---|
| Ear | Tone, character, "too much" | Very quiet faults, a repeat that is half a millisecond off |
| Picture | Start, length, level, gaps | Tone, and the pitch of a voice |
| Test | Exact numbers, many settings, every time again | Everything it doesn't ask about |

The pitch of a voice is there because I turn TIME while the echo plays, and then [the repeats bend in pitch](33-delay-time-like-a-tape-machine.md). It's easy to hear, but in a picture of a sung vowel you can't see it. The picture in the guide to my box uses a steady low tone instead.

## What a computer can't show

A computer checks the numbers, and the numbers are only a part of the box:

![On top the way of the sound through a box: input, audio chip, sound code, audio chip, output. A computer can check only the sound code, and only its numbers, not its time. Below, four real faults in my boxes that needed the real device. Time: in the first build for the ESP32 every block of sound came too late. The audio chip: my drum box popped after a silence because of a setting in the chip. Noise: a hum at 689 Hz, because the processor fell asleep between blocks. After the chip: the output jack of my sampler was about 23 dB quieter than the headphone socket inside. The cause can be a part or a wire. The number is a strong hint and not an exact loss, because the mixer's gain was not written down for one of the two recordings.](../images/render_left_for_the_bench.svg)

Each of them has its own page: [the time to make the next sound](27-audio-deadline.md), [the pop](04-clicks-at-the-edges.md#when-the-edge-is-smooth-and-it-still-pops), [the hum](01-hum-from-my-own-code.md) and [the lost volume](09-where-did-my-volume-go.md).

Time is the easiest one to forget. A computer is so fast that a slow program sounds perfect there. It waits politely for every number, and the audio chip doesn't.

Some decisions I check on the real box. TONE takes low tones out of the echo and the reverb, and at first I wanted it only to cut. Later I decided to add a small peak, listened to it on the real box and kept it.

How to record the box and measure it is in [the page about letting AI hear the device](41-letting-ai-hear-the-device.md), and [Who turns the knob?](42-who-turns-the-knob.md) is about sharing that work.

## Why this way

- A reverb is chosen by ear, so I wanted to hear it before the rest of the box was ready.
- If the file sounds good and the box doesn't, the sound code itself is probably fine, and I look at the time, the chip and the wires.
- Two files with the same voice and the same knobs differ only in what I changed.

The price is some order in the code. The sound part can't quickly read a pin or print a message, and somebody has to write the code around it twice. It's much easier at the start of a project than later.

None of this needs a simulator of the board. The sound code is ordinary C++, and a computer can run it as it is.

## Check it on your bench

This small example is an echo in one file and everything around it in another. It needs no board, only a computer with a C++ compiler, the program that turns code into something the computer can run:

- **Linux** (Debian, Ubuntu): `sudo apt install g++`
- **Mac**: `xcode-select --install`
- **Windows**: install [MSYS2](https://www.msys2.org/), open its UCRT64 window and type `pacman -S mingw-w64-ucrt-x86_64-gcc`

I built the example only on Linux.

1. Make an empty folder and save this in it as `echo.h`. It is the sound code. Notepad on Windows may save it as `echo.h.txt`, so check the name:

   ```cpp
   #pragma once

   // The sound code. It knows nothing about pins, chips or files.
   const int RATE = 44100;               // samples in one second
   const int TIME_MS = 300;              // from one repeat to the next
   const int LENGTH = TIME_MS * 44100 / 1000;
   const float FEEDBACK = 0.5f;          // how much goes round again
   const float BRIGHT = 0.5f;            // 1 keeps all high tones

   struct Echo {
     float memory[LENGTH] = {};
     int place = 0;
     float dull = 0;

     float process(float in) {           // one number in, one number out
       float out = memory[place];
       dull += BRIGHT * (out - dull);    // every round loses some high tones
       memory[place] = in + FEEDBACK * dull;
       if (++place == LENGTH) place = 0;
       return out;                       // only the echo
     }
   };
   ```

2. Save this next to it as `listen.cpp`. It plays a note into the echo, tests the echo and writes the file:

   ```cpp
   #include <cmath>
   #include <cstdint>
   #include <cstdio>
   #include <vector>
   #include "echo.h"

   const float PI = 3.14159265f;

   // A 16-bit mono WAV file: 44 bytes that describe the sound, then the sound.
   bool saveWav(const char *name, const std::vector<float> &sound) {
     FILE *f = fopen(name, "wb");
     if (!f) return false;
     auto number = [f](uint32_t n, int bytes) {   // the lowest byte first
       for (int i = 0; i < bytes; i++) fputc(n >> (8 * i) & 255, f);
     };
     uint32_t size = sound.size() * 2;
     fputs("RIFF", f);     number(36 + size, 4);
     fputs("WAVEfmt ", f); number(16, 4);
     number(1, 2);         number(1, 2);          // plain numbers, one channel
     number(RATE, 4);      number(RATE * 2, 4);   // bytes in one second
     number(2, 2);         number(16, 2);         // bytes and bits per sample
     fputs("data", f);     number(size, 4);
     for (float x : sound) number((uint32_t)lround(x * 32767), 2);
     return fclose(f) == 0;
   }

   // One short tick goes in. When does it come back?
   bool echoIsOnTime() {
     static Echo echo;
     const int expected = 13230;                  // 0.3 s, worked out by hand
     int arrived = -1;
     for (int i = 0; i < RATE && arrived < 0; i++)
       if (echo.process(i == 0 ? 1.0f : 0.0f) != 0) arrived = i;
     printf("echo after %d samples, expected %d: %s\n", arrived, expected,
            arrived == expected ? "ok" : "WRONG");
     return arrived == expected;
   }

   int couldNotWrite() {
     printf("could not write echo.wav, close it in other programs\n");
     return 1;
   }

   int main() {
     remove("echo.wav");                          // never play an old one
     if (FILE *old = fopen("echo.wav", "rb")) {   // still there?
       fclose(old);
       return couldNotWrite();
     }
     bool passed = echoIsOnTime();

     static Echo echo;
     std::vector<float> sound;
     float loudest = 0;
     for (int i = 0; i < 3 * RATE; i++) {         // three seconds
       float t = (float)i / RATE, note = 0;
       if (t < 0.25f) {                           // a plucked note, 220 Hz
         float fade = fminf(1, fminf(t / 0.002f, (0.25f - t) / 0.02f));
         for (int n = 1; n <= 12; n++)
           note += sinf(2 * PI * 220 * n * t) / n * expf(-6 * n * t);
         note *= 0.12f * fade;
       }
       float mixed = note + echo.process(note);
       sound.push_back(mixed);
       // A broken number (nan or inf) counts as very loud.
       loudest = fmaxf(loudest, std::isfinite(mixed) ? fabsf(mixed) : 1000);
     }

     printf("loudest %.1f dBFS\n", 20 * log10f(loudest));
     if (loudest > 0.25f) {                       // above -12 dBFS
       printf("too loud, no file saved\n");
       return 1;
     }
     if (!saveWav("echo.wav", sound)) return couldNotWrite();
     printf("saved echo.wav\n");
     return passed ? 0 : 1;
   }
   ```

3. Open a terminal in the folder with the two files, then build the program and run it. On Windows the terminal is the UCRT64 window, where `cd /c/Users/Me/echo` goes to the folder `C:\Users\Me\echo`.

   ```
   g++ -std=c++17 -O2 listen.cpp -o listen
   ./listen
   ```

   It should print this:

   ```
   echo after 13230 samples, expected 13230: ok
   loudest -14.7 dBFS
   saved echo.wav
   ```

4. **Before you listen, turn the volume of the computer down and take the headphones off.** A mistake in sound code can make a file as loud as your computer can play. Read the "loudest" line first. It is in [dBFS](glossary.md#dbfs), where 0 is the loudest a file can hold. This program doesn't save anything above −12, so if you change that limit, you lose the protection.

5. Play `echo.wav` and turn the volume up slowly. You should hear a short plucked note and its repeats. The first one is as loud as the note. Each later one is quieter, and its wave is about half as high. They also lose some high tones, but so little that you probably won't hear it before step 6. Then open the file in an audio editor, such as Audacity, and compare:

   ![The wave in echo.wav over the first 1.6 seconds. The note starts at 0. The first echo starts at 0.3 seconds and is as loud as the note, and each later one, at 0.6, 0.9, 1.2 and 1.5 seconds, is about half as high as the one before. The loudest point is at −14.7 dBFS, 0.18 of full scale. The test checks one thing, the start of the first echo at sample 13,230. Calculated in the same way as in the program.](../images/render_echo_file.svg)

6. Now break the echo on purpose in `echo.h`, one change at a time. Build, run, listen and look each time, and put the old value back. Open the file again each time, or the audio editor will still show the old one:

   | Change | The test | The picture | What you should hear |
   |---|---|---|---|
   | `44100 / 1000` to `44` | WRONG, 13200 | Looks the same | The same. The echo is only 0.7 ms early |
   | `BRIGHT` to `0.05f` | ok | Later repeats are lower, but nothing says "darker" | The first repeat is the same, the later ones are much duller and quieter |
   | `FEEDBACK` to `1.5f` | ok | No file | Nothing. The echo grows and the program stops at "too loud" |

   The last row shows why one test is not enough. The echo is on time, and it would still be far too loud.

If the first change doesn't turn the test to WRONG, the test is not looking at your echo. A test that can't fail tells you nothing, so break the code once for each new test.

Then put your own sound code in place of the echo. When you like the file, it's time for the board. **Before you load the program into it, turn the mixer down and take the headphones off.** The limit of −12 is in `listen.cpp`, so it doesn't protect you there. Then check on the board what the computer couldn't show.

## Going deeper

**The same file on the ESP32.** `echo.h` doesn't change. The audio chip sends whole numbers of 16 bits, usually in small packets ([blocks](glossary.md#block)), so the code around it converts them and calls the same function:

```cpp
#include <Arduino.h>
#include "echo.h"

static Echo echo;   // 53 KB, too big for a variable inside a function

void echoBlock(const int16_t *in, int16_t *out, int samples) {
  for (int i = 0; i < samples; i++) {
    float wet = echo.process(in[i] / 32768.0f);
    out[i] = lroundf(constrain(wet, -1.0f, 1.0f) * 32767);
  }
}
```

It compiles with Arduino-ESP32 3.3.9, but it was not run on a board. Reading from the audio chip and writing to it is up to your program. In mine this step also passes the newest knob positions to the effect before each block. If you want to use this echo for longer, round its tiny numbers to zero before you store them, see [When silence costs more than sound](34-when-silence-costs-more.md#what-worked).

**Use blocks on the computer too.** The program that makes files from my box runs the effect in blocks of 64 [samples](glossary.md#sample) (single numbers of the sound), and the knobs change only between blocks, as on the device.

**Work out the right answer separately.** The test in the example says 13230 and not `LENGTH`. With `LENGTH` it would repeat the mistake of the code and say "ok".

**Fill the output with something wrong first.** My test tools fill it with NaN ("not a number") before each run. If the effect forgets to write a sample, the hole can't pass for silence.

**Don't compare whole files to the last bit.** Another compiler or its math library can round the last bit differently. My project has two such tests, and they run only with the version their right answer was recorded on. For the rest, a small allowed difference is easier to live with.

**Tests for clicks.** My click test plays a low tone and looks for places where the wave bends more sharply than that tone can. The numbers are in [the page about knobs](32-knob-without-zipper-noise.md#what-worked).

**The test sound matters.** A calculated tone is good for tests, but for choosing a sound use a real voice or instrument. My first files had [an artificial vowel that was tiring to listen to](33-delay-time-like-a-tape-machine.md#how-i-chose-the-character-by-ear).

## Where this comes from

- DubVoxBox: [`fx_core`](https://github.com/jakubthedeveloper/DubVoxBox/tree/main/lib/fx_core/src), the sound code without hardware, and [`box_stage.cpp`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/lib/fx_device/src/device/box_stage.cpp), which runs it on the device
- DubVoxBox: [the task: the test tools](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tasks/T01-test-toolkit.md) and [the task: files to listen to](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tasks/T02-listening-render.md)
- DubVoxBox: [how to make the files and pictures](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/guide/README.md#rendering), with the text file for the knobs
- DubVoxBox: [the task: the reverb and its "th"](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tasks/T15b-space-smoothing-and-voicing.md)
- RudeBox: [the replaced input and output](https://github.com/jakubthedeveloper/RudeBox/blob/main/test/test_audio_signal_path/audio_io_fake.cpp) and [the tests that use them](https://github.com/jakubthedeveloper/RudeBox/blob/main/test/test_audio_signal_path/test_audio_signal_path.cpp)
- The voice in the diagram is [a recording by MrSeriousss](https://freesound.org/s/587506/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), here with the reverb of my box

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If you heard your program before the board did, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/43-listen-before-you-flash.md>
