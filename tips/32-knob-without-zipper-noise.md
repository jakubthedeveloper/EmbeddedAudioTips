# Turning a knob without a zipper noise: why does the sound rasp while I turn?

> **In short:** The program sees a turning knob as a row of steps, and each step makes a tiny jump in the sound. Many jumps in a row sound like a zipper being pulled. Let the value glide to each new position, a little on every [sample](glossary.md#sample). About 50 ms is long enough to hide the steps and short enough to feel like the knob follows your hand.

## The question

DubVoxBox is my echo and reverb box for voice and melodica. Its knobs are there to be turned while the music plays, for example to let the repeats swell and pull them back. I want to hear that move and nothing else.

When you turn a volume in a program and hear a rasp on top of the music that stops together with your hand, that is *zipper noise*. How do you get rid of it, and does the knob then come too late?

## What was going on

My box reads its knobs every 10 ms. Between two readings the program knows nothing new, so a turn that is smooth in your fingers arrives as stairs.

![Two columns, each with the volume above and the wave of a steady tone below, over 80 ms of a very fast turn. Left, straight from the knob: the volume goes up in seven stairs, one every 10 ms, and the wave jumps at each of them. Right, with a glide of 50 ms: the volume goes up in a smooth line, a bit later, and the wave grows without a jump. A dashed line in both volume charts is your hand, which moves evenly. Calculated, with a tone of 250 Hz.](../images/zipper_stairs_or_slope.svg)

A jump in the wave is a click, the same as when [a sound is cut in the middle](04-clicks-at-the-edges.md). One small click may pass unnoticed. A fast turn makes up to a hundred of them a second, and they join into a rasp. You hear it best on a smooth sound, such as a low held note, because there is nothing to cover it.

Reading the knob more often makes the stairs smaller, but they are still stairs.

## What I tried

### A filter on the knob

There is already a filter in my box that calms the knob down, so that [the value stands still when nobody touches it](20-knobs-that-stand-still.md). It also slows down a fast turn. Isn't that enough?

It isn't, because this filter gets a new value only when the knob is read.

![Three steps from left to right, each with the value over 120 ms around a sudden turn. The reading, 100 times a second, jumps from 0 to 1 at once. The knob filter, also 100 times a second, goes up in stairs, and the first stair is a quarter of the way. Both are the work of the processor that reads the knobs. The glide, 44,100 times a second, goes up in a smooth line without stairs. It is the work of the processor that makes the sound. Calculated for DubVoxBox, with 160 ms for the knob filter and 50 ms for the glide.](../images/zipper_from_hand_to_sound.svg)

So the last smoothing has to be done where the sound is made. In DubVoxBox it was a rule from the beginning: every setting that you can hear glides on its own, inside the effect that uses it. The two parts run on two processors, and [Can reading the knobs make gaps in the sound?](29-two-cores.md) is about the way between them.

### A glide with one stage

The simplest glide moves the value a small part of the remaining way on every sample. It starts fast and slows down as it gets closer, and it never goes past the target.

SEND, FEEDBACK and LEVEL of the echo worked this way at first, and their tests passed. The trouble came with TONE, which takes the low tones out of the echo. When TONE is all the way up, a low voice almost disappears. When it jumps back down, the voice comes out of near silence, and one of the project's tests found a click right at the start of the glide.

![Left, the volume over 60 ms after a jump from 0 to 1. With one stage, a single glide, it is steepest at the very start, so the line has a corner there. With two stages, where a second glide follows the first, it starts flat, gets steeper and flattens again, like a stretched S. Both are almost at the end after 50 ms. Right, the first 1.5 ms of a tone that comes out of silence this way, magnified. With one stage the wave leaves the silence at an angle, a corner. With two stages there is no corner, the wave grows from nothing. Calculated, with a tone of 440 Hz.](../images/zipper_one_or_two_stages.svg)

In a loud sound the corner is hidden. Next to silence nothing hides it, and making the glide longer doesn't take the corner away.

## What worked

The cure is a second glide that follows the first one. The first still starts with a corner, but the second only begins to move slowly after it. The whole way takes as long as before.

TONE got the second stage first, then SPACE, the level of the reverb. The other three followed after a harsher test, where every control except TIME jumped to one of its ends at random, 689 times a second. The test plays a clean tone. It compares how sharply the wave at the output bends with the sharpest bend of a tone that is just as loud and up to an octave higher. More than 3 times as sharp counts as a click. With one stage the worst place was about 13 times as sharp, with two stages it is 1.1.

These are tests on a computer. The corners they found in the echo were around −74 [dBFS](glossary.md#dbfs), so probably too quiet to hear. I still wanted every setting to start without a corner, and the second stage costs little: the whole effect takes about 3 % more time (measured on a computer).

There was also a test on the box itself, by hand and by ear: each knob over its whole range, listening for steps. The glides are still the same as before that test.

## How long may a glide take?

Long enough to hide the stairs, and short enough that the sound follows your hand. These are the times in my box, until the value is 99 % of the way there:

| Setting | Glide |
|---|---|
| SEND with the pedal, FEEDBACK, LEVEL, TONE | 50 ms |
| SPACE, the level of the reverb | 100 ms |
| The knob filter, before all of them | 160 ms |

The 50 ms come from the click test. It counts a quicker change of volume as a click, even when it glides.

The last few percent are hard to hear, so for playing I look at the moment when the change is halfway.

![How much of the voice goes into the echo after the pedal jumps from heel down to toe down. A glide of 50 ms alone is halfway at 13 ms. My box, with the knob filter of 160 ms and then the glide of 50 ms, lets in a quarter at 20 ms, is halfway at 35 ms and almost there at 170 ms. The same filter with a glide of 500 ms lets in a quarter only at 100 ms and is halfway at 158 ms. A line marks a sixteenth note at 120 beats per minute, 125 ms. Calculated from the first reading that sees the toe down, which can come up to 10 ms after the foot.](../images/zipper_how_late.svg)

The pedal opens the echo for the voice, and by ear it works very well. If the toe went down only at the moment when a word begins, the first consonant would go in quietly, because after 20 ms only a quarter of the voice gets through (calculated). With a glide of half a second instead of 50 ms that quarter would come only after 100 ms, so a short word would come back clearly quieter.

The time of the echo is a special case. There a glide bends the pitch, so it's a part of the sound and not only a repair: [Changing delay time like a tape machine](33-delay-time-like-a-tape-machine.md).

## Check it on your bench

This test turns the knob for you, always in the same way, so you can compare. You need the code from "Going deeper". The code was compiled for the ESP32, but this test was not run on a board. Turn the mixer down before you load each version, and don't wear headphones. Use a plain volume for this and not feedback.

1. Turn the volume knob in your box all the way up, because the test goes that far too. Then play a steady, smooth low tone, around 220 Hz, and bring the mixer up from zero only until you hear it well. Remember this place on the mixer and don't go above it later.
2. In place of the volume knob use a value that goes up and down once a second. Its steps are bigger than those of a real knob, to make them easy to hear:

   ```cpp
   float testKnob() {
     uint32_t ms = millis() / 30 * 30 % 1000;   // a new value every 30 ms
     return ms < 500 ? ms / 500.0f : 2 - ms / 500.0f;
   }
   ```

3. Multiply the sound by this value directly, without a glide, and bring the mixer up to the same place. The tone should swell and fall with a rasp or a row of ticks on top. That is the zipper. If you hear nothing, write 100 in both places where the calculation says 30. The steps are then bigger and the ticks louder. With the glide the tone will swell in soft waves, but without ticks.
4. Now send the value through the glide, with the mixer at the same place again. The tone should swell and fall in the same way, but cleanly.
5. Go back to the real knob, play music, bring the mixer up slowly and turn the knob fast in time with it. If the sound stays behind your hand, make the glide shorter. If you hear steps, make it longer.

If the rasp is still there in step 4, let the volume stand still:

| What you hear | What it probably is |
|---|---|
| Clean with the volume still, rasp when it moves | The glide moves once per [block](glossary.md#block) and not on every sample. |
| Rasp also with the volume still | Not the knob. The sound may be [coming too late](30-stuttering-when-sounds-overlap.md). |
| Clean in the test, crackle with the real knob | Look at the readings of the knob. A worn one or a loose wire makes them jump far. |

## Going deeper

**The glide with two stages.** This is a shorter version of the one in DubVoxBox. It was compiled for the ESP32 with Arduino and gave the same values as the original on a computer, but it was not run on a board:

```cpp
#include <math.h>

class Glide {
 public:
  Glide(float ms, float sampleRate)              // ms: time to get 99 % of the way
      : keep(expf(-6.638f / (ms * 0.001f * sampleRate))) {}

  void setTarget(float value) {                  // once per block
    target = value;
    if (!started) { first = second = value; started = true; }
  }

  float next() {                                 // once for every sample
    first  = zeroIfTiny(target + keep * (first - target));
    second = zeroIfTiny(first + keep * (second - first));
    return second;
  }

 private:
  static float zeroIfTiny(float x) { return fabsf(x) < 1e-15f ? 0.0f : x; }
  float keep;                                    // how much of the distance is left
  float target = 0, first = 0, second = 0;
  bool started = false;
};
```

And in the program:

```cpp
Glide level(50, 44100);                          // global, one for each setting

// for each block of sound:
level.setTarget(knobs.level);                    // or testKnob()
for (int i = 0; i < BLOCK; i++) out[i] = in[i] * level.next();
```

A few things are easy to miss:

- **The first value is taken at once.** Otherwise every setting glides up from zero at power-on.
- **In stereo, call `next()` once for both channels** and use the same value for left and right. Called twice, the glide is twice as fast and the two sides differ a little.
- **Zero is reached exactly**, so a closed SEND is really closed. `zeroIfTiny` does that, and [When silence costs more than sound](34-when-silence-costs-more.md) shows what happens to a fading number without it. Other values stop a hair before the target, 0.99998 instead of 1, so don't compare them with `==`.
- **Keep the target in its range.** If a wrong calculation gives "not a number" (NaN), it stays in the glide for good.

**The number 6.638** is where two equal stages are 99 % of the way. For one stage it is 4.605, the natural logarithm of 100. That is why each of the two stages is quicker than a single one, and the whole glide takes the same time.

**When every sample is too expensive.** TONE is a filter, and each new corner frequency needs a tangent, which is slow to calculate. There the glide moves every 16 samples, about 0.4 ms, and the filter holds its setting in between. How much of the tone the filter takes is a simple multiplication, so that part glides on every sample.

**How much noise is left?** This is a calculation for a tone of 220 Hz and a volume turned from 0 to 1 in half a second. It shows everything the turn added above 1 kHz, compared with the tone itself:

| Version | Noise above 1 kHz |
|---|---|
| Straight from the knob, a step every 10 ms | −51 dB |
| Only the knob filter, 160 ms | −50 dB |
| A glide of 50 ms with one stage | −91 dB |
| A glide of 50 ms with two stages | −121 dB |

One stage already does most of the work. If your sound never starts from silence, you may not need the second.

## Where this comes from

- DubVoxBox: [`smoother.h`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/lib/fx_core/src/dsp/smoother.h) and [`smoother.cpp`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/lib/fx_core/src/dsp/smoother.cpp), the glide with one and two stages, and [`fx_config.h`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/lib/fx_core/src/fx_config.h), the times
- DubVoxBox: [the first glides of the echo](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tasks/T09a-feedback-loop-and-smoothing.md), [TONE and its second stage](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tasks/T13-tone-filter.md) and [the second stage for the rest](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tasks/T16a-two-stage-gain-smoothers.md)
- DubVoxBox: [`tone_filter.cpp`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/lib/fx_core/src/effects/tone_filter.cpp), the glide every 16 samples, and [`click_detector.h`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/lib/fx_test_support/src/click_detector.h), the test for clicks
- DubVoxBox: [the analog board](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/analog/README.md), the pedal by ear

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If your knobs turn without a rasp now, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/32-knob-without-zipper-noise.md>
