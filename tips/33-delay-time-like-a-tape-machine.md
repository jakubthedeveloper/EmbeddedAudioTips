# Changing delay time like a tape machine

> **In short:** If the time of an echo changes at once, the sound clicks and a piece of it is lost or played twice. In my box the program imitates a tape instead: TIME changes the speed of the tape, the speed glides, and the repeats bend in pitch on the way to the new time. New sound then comes back in tune, but the old tail stays higher or lower until it dies away. How much the tape wavers and how dark the repeats get, I chose by ear from several versions.

## The question

DubVoxBox is my delay and reverb box for voice and melodica, built on an [ESP32](glossary.md#esp32) (a small processor board). Its TIME knob sets how long after my voice the echo comes, from 50 ms to 1.5 seconds.

I turn that knob while the echo is playing. What should the repeats do in that moment?

## Three ways to change the time

**At once.** The first version of my echo worked like this. The program keeps the last second and a half of sound and plays it from a place some way back. When TIME goes from 600 to 300 ms, that place jumps, and 300 ms of the voice are never played, which can be a whole word. In the other direction you hear 300 ms twice. The wave is also cut at the jump, so there is a [click](04-clicks-at-the-edges.md).

**The time glides.** The usual cure for a jumping knob is to [let the value glide](32-knob-without-zipper-noise.md). With the time of an echo this has a side effect, because the playing place then moves through the sound, and that changes the pitch. The glide is fastest at its start, so the pitch jumps at the first moment, and when the time gets longer the echo can even run backwards. I didn't build this one, because the calculation was enough.

**The speed of a tape glides.** This is what my box does. The pitch never jumps. It leaves smoothly, and it comes back quickly when the time gets shorter and slowly when it gets longer. It also never goes further than the two times ask for. With half the time that is one octave up, with twice the time one octave down.

![Two charts of how fast the echo is played during a turn of TIME, where 1 is its own pitch, 2 is an octave up and below 0 it runs backwards. Left, from 600 to 300 ms: when only the time glides, the pitch jumps at once to 5.6 times and falls back. With the tape it rises smoothly to 2 times and is back after about 0.6 seconds. Right, from 300 to 600 ms: when only the time glides, the echo runs backwards for a tenth of a second, at up to 3.6 times its speed. With the tape it falls smoothly to a half and is back after about 0.9 seconds. Calculated for a turn that takes no time and a glide of 0.3 seconds in both ways.](../images/tape_pitch_during_a_turn.svg)

## Why a tape bends the pitch, and why it comes back

On a tape echo one head writes the sound and another one plays it a moment later. In some machines TIME moves one of the heads, in others it changes the speed of the motor. My program imitates the second kind: the heads stay where they are, and a faster tape brings the sound to the playing head sooner.

![Three moments on a piece of tape between a writing head and a playing head that never move. 1. TIME is 600 ms and the tape is slow. The sound comes out at its own pitch. 2. TIME goes to 300 ms and the tape runs twice as fast. The sound between the heads was recorded slow and is now played fast, so it comes out an octave up. The new sound behind it is written with waves twice as long. 3. Only new sound is left between the heads. It was written and is played at the same speed, so it comes out at its own pitch, 300 ms later. An illustration, drawn as if the speed changed at once. In my box it glides in 0.3 seconds.](../images/tape_heads_stay_speed_changes.svg)

So what counts is the speed now compared with the speed when the sound was recorded. A quick turn gives a big bend. A slow turn gives a small one, because the speed doesn't change much between writing and playing.

The motor needs 0.3 seconds to reach its new speed. After that, one more echo has to pass before everything you play comes back at its own pitch.

## The old tail stays where it landed

FEEDBACK sends the echo back to the writing head, so it is recorded and played again. For these later repeats the bend doesn't go away.

![Two rows over 3.5 seconds. Upper row, what I sing: a word at the start, in black, and a new word at 2.1 seconds, in blue. Lower row, the echo, with the repeats in the same colors. TIME is 600 ms at first, and the first repeat has its own pitch. At 1 second TIME goes to 300 ms and the tape speeds up for 0.3 seconds. The next repeat is already almost an octave up. All later repeats of the old word come every 300 ms, are half as long and stay an octave higher until they are gone. The new word comes back at its own pitch, while the last of the old tail is still there. Calculated for a feedback of 0.8 without the filters, with the waves drawn much slower than in a voice.](../images/tape_tail_keeps_the_pitch.svg)

Everything that was on the tape before the turn stays at the new pitch until it dies away. Only what I play after the turn is in tune again. Turning slowly doesn't save the tail. It climbs or sinks a little with every repeat and lands in the same place. If I turn TIME back to where it was, the old tail comes back to its own pitch too. The echo code of the box did the same with a steady tone, in a test on a computer.

This matters when a long tail plays under a melody. Half the time puts the tail an octave up, two thirds of the time a fifth up, and three quarters a fourth up. Anywhere else it can clash with the next notes.

In my box each fifth of the TIME knob's travel is about one octave (calculated). I also turned the direction around after a trial: turning the knob up makes the tape faster, so the time gets shorter and the pitch goes up with my hand.

## How I chose the character by ear

With the glide done, the echo was still very clean. Each repeat was an exact copy of the one before, only quieter and a bit darker, and with a lot of FEEDBACK you could hear that. Real tape wavers, hisses, softens the peaks and loses high tones. Which of that did I want, and how much?

I didn't try to decide it from numbers. A program on the computer ran the same echo code as the box and saved the same sound as a file for each version, with one thing changed at a time. How to build your code so that it can do this is in [Listen before you flash](43-listen-before-you-flash.md).

![Five rows of versions, the one that stayed in blue. How much the tape wavers: not at all, a little (0.35 percent at most, stayed), a lot (1 percent at most, too obvious). Tape hiss: none (stayed), added on the way out, added inside the loop, where it builds up. Peaks rounded off: only the loud ones, each one a little with a cubic curve (stayed), another round curve called tanh. High tones cut above 6 kHz, 4.5 kHz (stayed) or 3.5 kHz (too dark). How the gap between two samples is filled: a straight line (stayed) or a smooth curve, where I heard no difference. Sound files made on a computer with the echo program of the box, compared by ear.](../images/tape_versions_by_ear.svg)

The strong waver was there to show what to listen for. The last row was decided by the price: I heard no difference, and the straight line takes less work.

**The test sound matters too.** The first files used an artificial vowel, and it was tiring to listen to, a kind of digital grinding. The limit of 4.5 kHz also needed a real voice, because every round through the echo takes away more of the high tones, and the repeats could die too fast. So I listened again to a recorded voice counting "one, two, three", and later to the box itself. The repeats die at a good pace, so it stayed.

There is no knob for any of this. The box has one sound of the echo.

## What it costs

- **You always hear the turn.** For a new time without a bend, for example between two songs, a program can fade from one playing place to another instead. My box doesn't do that.
- **Twice the memory.** The program stores the place on the tape next to every [sample](glossary.md#sample), and that needs as much room as the sound.
- **A rush after a big jump.** The tape runs very fast past the playing head for a moment, which costs [a lot of processor time](28-memory-for-echo-and-reverb.md#when-the-echo-stops-being-calm). On the box I turned TIME from end to end for five minutes and heard no gaps.
- **A trembling knob is heard as a trembling pitch**, so TIME needs [a value that stands still](20-knobs-that-stand-still.md).

## Check it on your bench

You can find out how any echo changes its time, a pedal, a plug-in or your own box. **Turn the volume down first and keep FEEDBACK well below the top**, because an echo that feeds itself can get loud quickly.

1. If you can, switch the [dry](glossary.md#dry-and-wet) sound off, so that you hear only the echo. Set TIME to about half a second and FEEDBACK to its lowest.
2. Hold one steady note, on a synthesizer or an organ sound. Turn TIME quickly to about half, listen, and turn it back.

| What you hear | What the echo does |
|---|---|
| Clicks or a crackle, and the pitch stays | The time jumps |
| No click, and the pitch stays | It probably fades between two places |
| A moment of sound backwards | Only the time glides. A tape can't do this |
| A slide up or down, and back, without a click | A tape, or a glide of the time. Step 3 helps to tell them apart |

3. Now the tail. Mark where TIME stands and set FEEDBACK to the middle. Play one short note, wait for two repeats and turn TIME to about half without playing anything more. If the repeats stay higher, turn TIME back to the mark while you can still hear them. If they come back to the pitch of your note, the echo works like a tape, as many analog echo pedals do. If they stay out of tune or sound smeared, probably only the time glides, because it records its own bends again (calculated for several quick turns).

If you are choosing a sound for your own echo, save the same recording through each version, and change one thing at a time. Use the voice or the instrument it is made for. Make one version with too much of the effect and one without it, so you know what to listen for. Then check the winner on the device.

## Going deeper

**The program.** It is a short version of the tape in my box, without the waver and the filters. It makes no sound: it sends a steady tone of 440 Hz through the echo, changes TIME between 300 and 150 ms and prints the pitch of the echo every 50 ms. It needs only an ESP32 board and the [serial monitor](glossary.md#serial-port) at 115200 baud. Uploading it replaces the program on the board, so unplug headphones and speakers first. It compiles with Arduino-ESP32 3.3.9, but it was not run on a board.

```cpp
#include <Arduino.h>

const int RATE = 44100;
const int ROOM = 13300;          // how many samples the tape holds, 0.3 s
const float GLIDE_S = 0.3f;      // the speed is 99 % of the way there after this time
const uint32_t GAP = 1UL << 30;  // tape between the two heads, in steps of its own

float *sound;                    // what was recorded
uint32_t *place;                 // and where on the tape
int latest = 0;                  // the newest sample
int held = 0;                    // how many are recorded
int back = 0;                    // how far back the playing head is
uint32_t tape = 0;               // how far the tape has moved
float speed = 0, wanted = 0;     // tape steps per sample
const float KEEP = expf(-4.605f / (GLIDE_S * RATE));

void setTime(float ms) {
  int samples = constrain((int)(ms * RATE / 1000 + 0.5f), 2, ROOM - 2);
  wanted = (float)GAP / samples;
  if (speed == 0) speed = wanted;  // the first time is taken at once
}

int at(int n) {                  // where the n-th newest sample is, 1 is the newest
  int i = latest + 1 - n;
  return i < 0 ? i + ROOM : i;
}

float echo(float in, float feedback) {
  speed = wanted + (speed - wanted) * KEEP;
  tape += (uint32_t)speed + 1;   // it may wrap around, the differences stay right

  float out = 0;
  if (back < held) back++;
  if (held > 0 && tape - place[at(back)] >= GAP) {
    while (back > 1 && tape - place[at(back - 1)] >= GAP) back--;
    int older = at(back), newer = at(back - 1);
    float part = (float)(tape - place[older] - GAP) / (place[newer] - place[older]);
    out = sound[older] + part * (sound[newer] - sound[older]);
  }

  latest = latest + 1 == ROOM ? 0 : latest + 1;
  sound[latest] = in + feedback * out;  // keep the feedback below 1
  place[latest] = tape;
  if (held < ROOM) held++;
  return out;
}

// The pitch of the echo of a steady 440 Hz tone, every 50 ms.
void playAndPrint(float ms, int rows) {
  static float swing = 0, before = 0;
  setTime(ms);
  Serial.printf("TIME %.0f ms:", ms);
  for (int row = 0; row < rows; row++) {
    float first = 0, last = 0;
    int swings = -1;
    for (int i = 1; i <= RATE / 20; i++) {
      float out = echo(0.3f * sinf(swing), 0);
      swing += 2 * PI * 440 / RATE;
      if (swing > 2 * PI) swing -= 2 * PI;
      if (before < 0 && out >= 0) {
        last = i - out / (out - before);
        if (swings++ < 0) first = last;
      }
      before = out;
    }
    Serial.printf(" %.0f", swings > 0 ? swings * RATE / (last - first) : 0);
  }
  Serial.println();
}

void setup() {
  Serial.begin(115200);
  delay(1000);
  sound = (float *)malloc(ROOM * sizeof(float));
  place = (uint32_t *)malloc(ROOM * sizeof(uint32_t));
  if (!sound || !place) {
    Serial.println("not enough memory");
    while (true) delay(1000);
  }
  playAndPrint(300, 10);
}

void loop() {
  playAndPrint(150, 12);
  playAndPrint(300, 16);
}
```

On a computer the same code printed this. 0 means that no echo has arrived yet:

```text
TIME 300 ms: 0 0 0 0 0 0 440 440 440 440
TIME 150 ms: 571 737 814 796 542 476 455 447 443 441 441 440
TIME 300 ms: 376 291 253 236 229 261 308 354 390 414 427 434 437 439 439 440
```

The pitch doesn't quite reach an octave here, because an echo of 150 ms is over before the motor has its full speed.

To use it for sound, call `echo()` once for every sample and mix the result with your voice yourself. The program needs 8 bytes per sample, so [a longer echo has to go to the memory outside](28-memory-for-echo-and-reverb.md#seconds-into-bytes).

**Before you turn the feedback up, put in the rounding of the loud peaks from below, start with 0.5 at most and keep the mixer down, without headphones.** Without it a high feedback can make the echo many times louder than what you play (calculated). The other end needs care too. With feedback, also round tiny numbers to zero before you store them, or the tail can get stuck at them instead of ending in silence, see [When silence costs more than sound](34-when-silence-costs-more.md).

**How it finds the place.** The two heads are always `GAP` steps of tape apart. Each sample gets a note of how far the tape had moved when it was recorded. The playing head walks forward until the sample under it is exactly `GAP` behind, and this place usually lies between two samples, so it mixes the two. At a steady speed the head moves one sample at a time.

**Whole numbers.** `tape` runs past the end of its 32 bits many times a minute, and that does no harm: the difference between two whole numbers stays right as long as it's smaller than the full range. The speed in this short version is a `float`, which stops a tiny bit before its target, so the time can be a few samples off. The box counts the speed in whole numbers too, so without the waver it lands exactly on the samples.

**The limit of the bend** is the ratio of the two times. The whole TIME range is 30 to 1, almost five octaves. In a test on a computer a small jump of the time, without any glide, gave 198 where anything above 3 counts as a click. The glide passes the same test.

**The waver** is three small changes of the tape speed added together: a slow wave of 0.2 % at 0.6 Hz (called *wow*, about 3.5 cents, which are hundredths of a [semitone](glossary.md#semitone)), a faster one of 0.05 % at 8 Hz (*flutter*), and a slow random drift of up to 0.1 %. The drift is there so that no two repeats are alike. The longer the echo, the more the speed can change between writing and playing. A tape that sometimes runs slower needs a little spare length, and mine has 1 %.

**The rounding of loud peaks** sits inside the loop, on what goes back to the tape. It adds a soft overtone to every repeat after the first, more to the loud ones, and it never makes a repeat louder than the one before:

```cpp
float softPeaks(float x) {  // never above 0.9
  if (fabsf(x) >= 1.35f) return copysignf(0.9f, x);
  return x * (1 - 0.1829f * x * x);
}

sound[latest] = in + softPeaks(feedback * out);
```

For another limit `c` write `1.5 * c` in place of 1.35 and `4 / (27 * c * c)` in place of 0.1829.

**The straight line between two samples** and the smooth curve gave almost the same sound: in two test files the difference was 29 and 37 dB below the echo (measured in the files). The curve took about 9 % more time (measured on a computer).

## Where this comes from

- DubVoxBox: [the task: the tape motor](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tasks/T09b-tape-motor.md), with the reason against gliding the time, and [the commit that brought it](https://github.com/jakubthedeveloper/DubVoxBox/commit/0ed34e6)
- DubVoxBox: [`tape_motor.cpp`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/lib/fx_core/src/dsp/tape_motor.cpp), the speed, [`tape_read_head.cpp`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/lib/fx_core/src/dsp/tape_read_head.cpp), the playing head, and [`tape_delay.cpp`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/lib/fx_core/src/effects/tape_delay.cpp), the whole echo
- DubVoxBox: [the task: the tape character](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tasks/T09c-tape-character.md), with all versions and the choice, and [the comparison of the line and the curve](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tasks/T10-delay-building-blocks.md)
- DubVoxBox: [`fx_config.h`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/lib/fx_core/src/fx_config.h), all the numbers, and [the specification](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/SPEC.md), "Delay"

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If your echo now bends instead of clicking, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/33-delay-time-like-a-tape-machine.md>
