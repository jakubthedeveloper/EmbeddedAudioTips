# Many sounds, one output: why does my drum loop get quieter when I add more?

> **In short:** When several sounds play at once, their sum can be too big for the output. If you divide it by the number of sounds, it always fits, but the drum loop gets quieter with every pad you hit, even when the new sound is almost silent. Now my sampler adds the sounds at their own volume. A *limiter* sees every loud place 1.45 ms before it is played, and turns the mix down only around it.

## The question

Samplotron is my sampler, built on an ESP32 (a small processor board). It can play up to 32 sounds at once, but it has one output. So how loud should each of them be?

At first I made every sound quieter to leave room for the others. That was one of the reasons why [my sampler was much too quiet](09-where-did-my-volume-go.md), so I looked for another way.

## What was going on

Mixing in a program is only adding. A sound is a row of numbers called [samples](glossary.md#sample). The program takes the next number of every sound that plays, adds them, and sends the result to the output.

The output takes numbers up to 32,767 and no more. This is its ceiling. Two sounds that fit below it on their own may not fit together:

![Three waves on one scale over 50 ms, calculated. Sound 1 is a 100 Hz tone and sound 2 a 140 Hz tone, each with its tops at 75% of the ceiling. Added together they reach up to 150%, over the ceiling, where both go the same way. In between they work against each other and the sum is almost nothing. The output would cut the tops that don't fit, and that sounds harsh.](../images/voices_sum_over_the_ceiling.svg)

If the program does nothing about it, the tops are cut off flat. This is called [clipping](glossary.md#clipping), and you hear it as a harsh edge on the loudest hits.

But the sum is too big only in some places. Eight loud sounds can reach eight times the ceiling, but only when all their tops meet at the same moment. Most of the time they don't.

## What I tried

**A fixed share.** The first mixer gave each sound one eighth of its level. Eight sounds always fit then. But one sound alone was also eight times smaller, which is 18 [dB](glossary.md#db) down.

**Dividing by the number of sounds.** The next version counted how many sounds were playing. A single sound got more level than before, and from the third sound on, every new one turned all of them down. That looks fair, but the program counts files and doesn't know what is in them. This is what plain division does with two sounds:

![Three rows over 4 seconds, an example, calculated. A pad hit starts at 1 s and has died away by 2 s, but its file goes on, silent, until 3 s. The loop divided by the number of sounds is half as high from 1 to 3 s, also while the pad is silent, and then it jumps back up. The loop added at full level stays the same all the time. Both sounds together fit below the ceiling here, so nothing had to be turned down.](../images/voices_silent_tail_turns_it_down.svg)

A cymbal that fades for three seconds would hold the drums down for three seconds, and then they would come back for no reason that you can hear. In my version the loop could drop by up to 8.9 dB, to about a third, when seven other sounds joined it (calculated).

It still wasn't safe. The program needed some 20 ms to turn the sounds down, and a drum hit is the loudest at its start. Five hits at full level, started at the same moment, could go over the ceiling (calculated).

**A limiter in the wrong place.** That version had a *limiter* too, a piece of code that turns the sound down when it's too loud. But I used a ready-made mixer from a library, and it cut the sum to fit the output before the limiter got it:

![Two orders of the same steps, with small waves of a sum that is too loud, an illustration. Before: each sound is turned down to 22% or less, the sounds are added with room above the ceiling, the sum is cut to fit the 16-bit output and what is over the ceiling is lost, and the limiter gets tops that are already flat. Now: each sound has its own volume, the sounds are added with room above the ceiling, the limiter gets the whole wave and turns it down, and then it has to fit the output, with nothing left to cut. After that comes the codec. The old limiter got tops that were already flat, and it can't make them round again.](../images/voices_cut_before_the_limiter.svg)

The *[codec](glossary.md#codec)* at the end is the chip that turns the numbers into sound.

## What I changed

The sampler now has a mixer of its own. It adds the sounds at the volume that I set for each of them, as [float](glossary.md#float) numbers (numbers with a decimal point), which have a lot of room above the ceiling. Then comes the limiter, and only after it the sum is made to fit the output.

The new limiter also looks ahead. A limiter that reacts to the wave as it goes out is always late, because it learns about a loud top when the top is already there. Mine lets the sum wait for 64 samples, 1.45 ms. In that time it sees what is coming and turns down before the loud place goes out. The gain in the drawing is the number by which the sum is multiplied, so 0.5 means half as high:

![One loud hit over a quiet tone through two limiters, calculated, 9 ms of sound. Without look-ahead the gain falls from 1 to 0.51 when the wave is already over the ceiling, so the first top comes out flat. With look-ahead, as in my sampler, the sum waits 1.45 ms, the gain goes down during that time, and the first top comes out round. After that the gain climbs back slowly in both. With look-ahead everything comes out 1.45 ms later, also when nothing is too loud.](../images/voices_limiter_looks_ahead.svg)

After the loud place the limiter lets the sound come back slowly. If it had to turn down to a half, it needs about 35 ms to come back (calculated).

The tests run the real mixing code of the sampler on a computer:

- One sound alone comes out exactly as it is in the file.
- A silent sound doesn't change the others.
- With 32 equal tones at full level the output never goes over the ceiling, and the tone keeps its shape.

## Why this way

| | One sound alone | The loop when others join | When the sum is too big |
|---|---|---|---|
| A fixed share, 1/8 each | very quiet | stays | can't happen with up to eight sounds |
| Divide by the number of sounds | full level | drops with each new sound | can't happen once the level is down |
| Divide by the square root of that number | full level | drops, but less | can still happen, when the tops meet |
| Only add and cut | full level | stays | harsh |
| Add, then a limiter | full level | stays | everything goes down for a moment |

I chose the last one, because it does nothing until there is a reason. It has a price too:

- All sound comes out 1.45 ms later, as if you stood half a meter further from the speaker.
- A very loud hit turns down everything, so the loop dips for a moment together with it. If this happens on every beat, you may hear the mix breathe.
- A deep bass is so slow that the gain moves within one wave and bends it a little. With a 50 Hz tone twice as high as the ceiling, about 4% of what comes out is not the tone. When the tops are simply cut it's 23% (both calculated, the first with the code of the sampler).

So the limiter is for the loud moments. If it works all the time, turn the sounds down a little.

A fixed share is still a good choice for a simple box with two or three sounds. It adds no delay, and the balance between the sounds never changes. The price is a quieter output, and [the noise of the codec](16-analog-volume-knob.md#what-happens-to-the-noise) is closer to the music.

## Check it on your bench

**Take the headphones off and turn the mixer down before each upload and each test**, because a steady tone is unpleasant when it's loud, and a mistake in mixing can be very loud. If the board drives a speaker of its own, switch the power off and unplug the speaker first, because the mixer doesn't turn it down.

Bring the level up slowly each time, and put the headphones on only when you know how loud it is. After the change everything may be louder than you are used to, up to 18 dB if each sound had one eighth before.

You need three files: a drum loop, ten seconds of silence, and a steady 1 kHz tone that almost reaches the ceiling, at −1 dBFS (decibels below the ceiling). The commands that make the last two are in [Going deeper](#going-deeper).

1. Put copies of the silent file on seven pads, or as many as you have. Play the loop and start the silent files over it, one after another. The loop has to stay as loud as it was. If it gets quieter, your program or library turns the sounds down because of their number. Use several, because my old version changed nothing until the third sound.
2. If you have no limiter yet, add the one from [Going deeper](#going-deeper) and print once a second how far it turned the sound down. Don't print from the part of the program that makes the sound, because [printing takes time](27-audio-deadline.md).
3. Play the tone alone at full volume, 1.0 in the code. The limiter should say 0 dB, so it does nothing.
4. Turn the mixer down again, set the volume of the tone to 2.0 in the code and play it. The tone has to sound as clean as before:

   | The limiter says | You hear | What it means |
   |---|---|---|
   | about −5 dB | a clean tone | It works. |
   | about 0 dB | a harsh tone | The sound is cut before it gets to the limiter. Look for a 16-bit number (`int16_t`) on the way, also in the library. |
   | 0 dB | a clean tone, about as loud as before | Something keeps the volume at 1.0 or below. Remove that limit for the test, or play the tone twice, started at the same moment. |
   | about −5 dB | a harsh tone | The sound is spoiled after the limiter or at your mixer's input. Turn the mixer's gain down first. |

5. Turn the mixer down, set the volume in the code back to 1.0 and play your music. If the limiter often turns down by more than 6 dB (it prints −7, −8 and so on), turn the sounds down until it works only on the loudest hits.

If the sound breaks up when you add more sounds, the program is probably too slow, and that is another problem: [Stuttering when sounds overlap](30-stuttering-when-sounds-overlap.md). A click when a sound starts or stops is explained in [Clicks at the edges of a sound](04-clicks-at-the-edges.md).

## Going deeper

**The limiter.** This is a short version of the one in the sampler, for a sample rate of 44,100. It compiles for the ESP32 with Arduino-ESP32 3.3.9, but it was not run on a board. On a computer it was compared with the code of the sampler, on up to 32 sounds at once, and the results differed by at most 2 (of 32,767).

```cpp
#include <Arduino.h>
#include <algorithm>
#include <cmath>

const int   AHEAD   = 64;            // 1.45 ms at 44,100 samples a second
const int   RAMP    = 32;            // the way down, keep it below AHEAD
const float CEILING = 32767.0f;      // the largest 16-bit number
const float BACK    = expf(1.0f / (44100 * 0.050f));  // the way back up

struct Frame { float left = 0, right = 0, limit = 1; };
Frame waiting[AHEAD];                // the sum, on its way to the output
int   place = 0;
float gain  = 1;                     // 1 = the limiter does nothing

int16_t toInt16(float x) {
  return lroundf(std::max(-CEILING, std::min(CEILING, x)));
}

// left and right: the sum of all sounds, not cut anywhere before
void limitFrame(float left, float right, int16_t out[2]) {
  Frame &now = waiting[place];       // this one came in 64 samples ago
  gain = std::min({gain * BACK, now.limit, 1.0f});
  out[0] = toInt16(now.left * gain);
  out[1] = toInt16(now.right * gain);

  float peak = std::max(fabsf(left), fabsf(right));
  float needed = peak > CEILING ? CEILING / peak : 1.0f;
  if (needed < 1.0f) {               // too loud: plan the way down
    float step = (needed - gain) / RAMP;
    for (int i = 1; i < AHEAD; i++) {
      Frame &later = waiting[(place + i) % AHEAD];
      later.limit = std::min(later.limit, gain + step * std::min(i, RAMP));
    }
  }
  now = {left, right, needed};
  place = (place + 1) % AHEAD;
}
```

And this is how to use it. `nextSample(n)` is your own function that gives the next number of sound `n`, from −32,768 to 32,767, or 0 if it isn't playing:

```cpp
const int SOUNDS = 8;
float volumeOf[SOUNDS];              // 1.0 = as loud as in the file
volatile float lowest = 1;           // since the last print

void nextFrame(int16_t out[2]) {     // call it for every sample
  float sum = 0;
  for (int n = 0; n < SOUNDS; n++) sum += nextSample(n) * volumeOf[n];
  limitFrame(sum, sum, out);         // the same sound left and right
  if (gain < lowest) lowest = gain;
}

void printLimiter() {                // once a second, not in the audio part
  Serial.printf("limiter: %.1f dB\n", 20 * log10f(lowest));
  lowest = 1;
}
```

Collect the results into a block before you hand them to the audio output, because [a call for every sample](30-stuttering-when-sounds-overlap.md#going-deeper) takes time that the sounds need.

**It costs the most in the loudest moment.** While the sum is over the ceiling, this code goes through the 63 other waiting places for every sample. So when you check [if your program is fast enough](27-audio-deadline.md), do it with many loud sounds at once.

**Down first, then hold.** The gain reaches its new value after 32 samples and stays there until the loud top goes out. The longer a wave rises, the more often the plan is made again, and each place keeps the lowest gain that any plan gave it.

**Back up by multiplying.** Each sample the gain is multiplied by a number just above 1, which makes about 0.17 dB more in each millisecond. The first version of this limiter went a fixed part of the way back to 1 instead. After a deep cut that is much too fast, and the last top came out flat when 32 equal tones stopped together. So test the limiter also at the moment when the loud sounds end.

**Left and right.** Both sides get the same gain, and the louder side decides. If each side had its own, a loud hit on the left would turn down only the left, and the music would seem to move to the right for a moment. The sound files in my sampler are mono, so both sides are the same there.

**If you add in 16-bit numbers without any check**, the sum doesn't even stop at the ceiling. It jumps to the other end: 20,000 + 20,000 gives −25,536, and you hear a loud crackle. Use `float` or `int32_t` for the sum.

**A little room for the codec.** The limiter keeps the numbers below the ceiling, but the analog wave between two samples can go slightly higher. My sampler uses the full 32,767. If your loudest hits still sound rough, try a `CEILING` of 29,204, which is 1 dB lower.

**The test files.** Both commands use the free program `ffmpeg`:

```bash
ffmpeg -f lavfi -i "sine=frequency=1000:sample_rate=44100:duration=4" \
  -af "volume=17dB,afade=t=in:d=0.01,afade=t=out:st=3.99:d=0.01" \
  -ac 1 -c:a pcm_s16le tone.wav
ffmpeg -f lavfi -i "anullsrc=r=44100:cl=mono" -t 10 -c:a pcm_s16le silence.wav
```

## Where this comes from

All in the public [Samplotron](https://github.com/jakubthedeveloper/Samplotron) repository:

- [`sampler_mixer.cpp`](https://github.com/jakubthedeveloper/Samplotron/blob/main/src/sampler_mixer.cpp), the mixer and the limiter, and [its tests](https://github.com/jakubthedeveloper/Samplotron/blob/main/test/test_audio_mixer/test_main.cpp)
- [documentation.md, "Mixing level policy"](https://github.com/jakubthedeveloper/Samplotron/blob/main/docs/documentation.md#mixing-level-policy), the options and why they were rejected
- Commits: [dividing by the number of sounds](https://github.com/jakubthedeveloper/Samplotron/commit/7534f78), [the new mixer](https://github.com/jakubthedeveloper/Samplotron/commit/0ee2330), [the slower way back up](https://github.com/jakubthedeveloper/Samplotron/commit/953aa90)

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If your drum loop now stays as loud as it was when other sounds join in, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/31-many-sounds-one-output.md>
