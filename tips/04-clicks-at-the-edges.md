# Clicks at the edges of a sound: why does my sampler click?

> **In short:** When a sound is cut in the middle of a wave, the wave jumps, and we hear the jump as a click. In my sampler I fixed it by letting the old sound fade out on its own while the new one plays, and by adding a tiny ramp at both ends of every sound.

## What I heard

Samplotron is my sampler, played from pads and [MIDI](glossary.md#midi). It clicked when I hit the same pad again before its sound had ended (a *retrigger*), and there was a small pop when a sound played to its end.

If you hear a noise at power-on, see [My box makes a noise when I switch it on](05-noise-at-switch-on.md).

## What was going on

Digital sound is a long row of numbers, 44,100 for each second. Each number is a *[sample](glossary.md#sample)* and says where the loudspeaker should be at that moment. Usually neighboring samples are close to each other and the wave is a smooth line.

If you cut the wave at its highest point, one sample says "far out" and the next one says "zero". A sudden step like that holds a little of every pitch at once, and we hear a click.

![Two charts of the same tone. On the left it stops at its highest point and drops to zero in one step. On the right it is turned down over its last 35 samples and reaches zero without a step.](../images/click_cut_or_faded.svg)

The same happens at the start, if the first sample is far from zero. A retrigger has both problems at once, because the old sound stops and the new one starts.

## What I tried

The obvious cure is a *fade*, which turns the volume down quickly instead of cutting. I tried five things and the click survived them all:

1. Fades on retrigger, some short, some longer.
2. Fading the old sound out first, and only then starting the new one.
3. Switching off the parts of the player in a different order.
4. Sliding the very last sample down to zero.
5. Letting the fade run without making the rest of the program wait.

So I stopped guessing and tried to see the click instead. Printing messages while playing made the sound stutter, so I stored them in memory and read them later. They showed the wave falling from about 3,000-5,000 straight to 0, on a scale that ends at 32,767, mostly when the new sound began.

## What worked

### The restart

The same sound always used the same *voice* (one of the players that can sound at once), so the old sound had to make room for the new one. Now the new sound takes a free voice and the old one fades out on its own.

![Two timelines of a pad hit twice. Before, the old sound is cut at the second hit. Today it fades out in 6 milliseconds while the new sound plays, and the new one starts with a ramp of 0.8 milliseconds.](../images/click_retrigger_versions.svg)

My first fade for that old sound was too short. The audio output takes sound in chunks, and the fade could start and end between two of them. The one I use now is longer and turns the volume down a little on every sample.

![Loudness of the old sound over 13 milliseconds, with a line every 2.9 ms where the output takes a chunk. The first fade, 1.2 ms long, starts and ends between two lines, so what goes out is a cut. Now the fade counts samples and goes out over 6 ms.](../images/fade_between_chunks.svg)

After that the restart sounded acceptable.

### The start and the end

In a test, the real playback code ran on a computer with a sound that starts and ends far from zero, and the wave jumped by about 12,000 in a single sample.

Now every sound rises over its first 35 samples and falls over its last 35, about 0.8 ms each. For the same test sound the largest step is about 514 (calculated).

### When the edge is smooth and it still pops

Not every pop at the end of a sound comes from a cut wave. RudeBox, my drum synthesizer, popped too, but its sounds die away to almost nothing, so there was no edge to smooth. The pop came from the *[codec](glossary.md#codec)* (the chip that turns numbers into voltage) after a stretch of silence. When my code switched off the chip's mute, it also cleared the settings stored next to it. I kept their factory values and the pop was gone.

## Why this way

Every fade takes something from the music. I had switched off an early fade-in because it chopped the start of percussive sounds, and the ramp at the start is now only 0.8 ms. The fade-out at a restart is short because two copies of the same sound, slightly apart, color each other.

## Check it on your bench

Turn the volume down first, especially in headphones, because a click can be loud.

If the clicks come in the middle of a sound that simply plays on, look at [Stuttering when sounds overlap](30-stuttering-when-sounds-overlap.md) first.

To check if a click at the end comes from the numbers or from the chip, take a sound that clicks and fade out its ending in an audio editor. Save two versions, one with 1 second of pure silence added and one with 3 seconds, and play both.

![Three results of one test, each with 1 second and 3 seconds of silence after the sound. No pop: the edge of the sound, so add a short fade in your code. A pop at the end of the file, later with the longer silence: the way your program ends a sound. A pop at the same moment in both: the chip and its mute settings.](../images/numbers_or_chip.svg)

To check a click at a restart, change your code for a moment so that the old sound plays on instead of stopping. If the click goes away, the way you stop the old sound is the cause. Use a long steady tone, because a drum hit can hide a click.

## Going deeper

**The ramp at both ends.** `distance` counts samples from the nearer end of the sound, and `kEdgeFrames` is 35:

```cpp
const float x = static_cast<float>(distance) / kEdgeFrames;
const float edge = x * x * (3.0f - 2.0f * x);   // "smoothstep"
```

The curve is flat at both ends, so the fade itself has no corners. The tests allow a step of 900 at a start or retrigger, and 1,000 at an end with another sound playing. Very short sounds get quieter, because the two ramps overlap.

**Three more tries that failed.** Two players side by side inside one voice still clicked. Silencing the first sample of the new sound made no reliable difference. Starting the new sound where its wave matched the old one was a bad trade, because it no longer began at its beginning.

**Three ways to get a fade wrong**, all from this project:

- *Follow the clock instead of the samples.* The 1.2 ms fade checked the clock once per pass through the program. The audio output takes 128 samples at a time, and 1.2 ms is only 53 samples. If the fade did meet a chunk, it was a step or two, not a slope.
- *Count samples that were never played.* When the mixer was full it refused a sample, but the fade moved on anyway, and the retry was turned down twice. A fade could finish without being heard. Now it moves only when a sample is accepted.
- *Lose the remainder.* The 6 ms fade is 265 samples long. Whole-number division left a bit over, which fell away as a last step of 108. Spread along the fade, it keeps every step below 48.

**Other fade times.** 12 ms when every sound is stopped at once, 9 ms when a loop is stopped.

**The codec setting.** Both devices use an ES8388. Its [register](glossary.md#register) `0x19` (DAC Control 3) holds the mute bit together with other control bits.

| Value | Meaning |
|---|---|
| `0x00` | Unmuted, all other bits cleared, including the soft volume ramp: popped on RudeBox |
| `0x22` | Unmuted, factory bits kept |
| `0x26` | Muted, factory bits kept |

To mute or unmute, change only bit 2.

**What the tests cannot tell.** They run the real playback code with a simulated SD card and audio output. They see jumps in the numbers, but not the chip, the wiring or the loudspeaker.

## Where this comes from

- Samplotron: [todo.md](https://github.com/jakubthedeveloper/Samplotron/blob/main/todo.md), [audio-regression.md](https://github.com/jakubthedeveloper/Samplotron/blob/main/docs/audio-regression.md), [documentation.md](https://github.com/jakubthedeveloper/Samplotron/blob/main/docs/documentation.md)
- The attempts that failed: [960ffaa](https://github.com/jakubthedeveloper/Samplotron/commit/960ffaa), and the longer list deleted in [cff8162](https://github.com/jakubthedeveloper/Samplotron/commit/cff8162), which gave the new sound its own voice
- The fades: removed in [5dc0420](https://github.com/jakubthedeveloper/Samplotron/commit/5dc0420), back per sample in [9abbebd](https://github.com/jakubthedeveloper/Samplotron/commit/9abbebd), repaired in [0ee2330](https://github.com/jakubthedeveloper/Samplotron/commit/0ee2330), ramps and tests in [30bb6ba](https://github.com/jakubthedeveloper/Samplotron/commit/30bb6ba)
- The codec setting: RudeBox [6be0d1e](https://github.com/jakubthedeveloper/RudeBox/commit/6be0d1e), Samplotron [7e71a89](https://github.com/jakubthedeveloper/Samplotron/commit/7e71a89)

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If your samples play without clicks now, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/04-clicks-at-the-edges.md>
