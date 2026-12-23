# From a hard hit to an expressive sound

> **In short:** On the pad of my drum synth, a harder hit should be louder and start at a higher pitch. My early versions could measure a hit before it reached its full height, so a strong hit could count as a softer one (calculated for an example hit). Now the program looks at the hit for about 3 ms and turns its height into one number from 0 to 1, and knobs on the panel set how much that number changes the sound.

## The question

RudeBox is my drum synthesizer, played from a pad. Nobody hears the signal from the pad. It's only a short wave, and it gets higher when I hit harder. The drum sound is made by the program, so the program also has to decide what a hard hit sounds like. If every hit gave the same drum, the pad would be just a switch.

A real drum gets louder when you hit it harder, and its pitch can start higher and then fall. I wanted the strength of the hit to change both.

![Block diagram of the RudeBox program. The wave from the pad goes to a block that finds how high it gets. The SENSITIVITY knob turns this height into one number, the strength, from 0 to 1. The strength goes to four places: the loudness, where the AMP VEL knob sets how much it changes; the pitch at the start, with the PITCH DROP and PITCH VEL knobs; the click at the beginning, which gets 50 to 100 percent of the level set with CLICK; and a light on the panel that is brighter for a harder hit. The check that throws out false hits is left out.](../images/one_hit_four_results.svg)

The number in the middle is called *velocity*, in my code and in [MIDI](glossary.md#midi). I call it strength here. Before it is calculated, the program checks if there was a hit at all. [A hit or just a spike?](18-hit-or-spike.md) is the page about that check.

## What I tried

### Measuring too early

The strength is the highest point of the wave, but the wave needs time to get there. In the example below it takes almost 3 ms.

![Chart of an example hit, 0.16 volts high at the codec input, which reaches its top about 2.8 milliseconds after it begins. Four bars below show which part each version of the program looked at. In this example a block of sound ends 0.3 milliseconds after the hit begins. The first version looked until the end of the block and reads 0.04 volts. The second version looked at 8 samples, 0.18 milliseconds, and reads 0.03 volts. The third version looked at 8 samples and the rest of the block, and reads 0.04 volts. The current version looks at 128 samples, 2.9 milliseconds, and reads the full 0.16 volts. The hit is an example and the readings are calculated for the RudeBox pad input, with BAT85S diodes as the example.](../images/when_to_measure_the_hit.svg)

The program gets the sound in [blocks](glossary.md#block) of 5.8 ms. My first version took the highest number from the block in which the hit began. When a hit began near the end of a block, the program saw only its first moment, so two equal hits could give two different drums.

Then I added a check that looked at 8 samples (single measurements, 44,100 of them in a second), and took the strength from the same 8. This didn't depend on the block anymore, but for a wave like this one it was much too early. The program measured how the wave starts, not how high it gets.

The repair came in two steps. First I let the program take the highest number from the rest of the block too. That helped only when enough of the block was left. Then I made the check for false hits longer, 128 samples instead of 8, and the strength got the same 2.9 ms.

My example wave fits in that time. Yours can be slower, and [the first test below](#does-the-program-see-the-whole-hit) shows if it is.

### A scale that ended too low

At first the hardest hit on my scale was 3,000, when the [codec](glossary.md#codec) (the chip that turns sound into numbers) can give up to 32,768. That is about 0.06 V, and everything above it counted as equally hard. The example hit, at 0.16 V, would already be far over it.

When I let the program look at the rest of the block, I also raised this value to 10,000. With SENSITIVITY in the middle, the hardest hit is now at 0.21 V. That is close to the voltage at which [the diodes that protect the input](13-protecting-an-input.md#why-the-drum-doesnt-mind) cut the wave (calculated with an example type of diode), so a higher scale would not give me much more.

### A knob that could only make the drum quieter

The AMP VEL knob sets how much the strength changes the loudness. In its first version, every hit had the full level with the knob at zero. When I turned it up, the soft hits got quieter and the hardest ones stayed as they were.

So I lowered the level at zero to 55%. Now, when I turn the knob up, soft hits get quieter and hard hits get louder.

## How it works now

### From height to strength

SENSITIVITY changes two things at once: which height counts as the hardest hit, and the shape of the way up to it.

![Calculated chart of the strength from 0 to 1 against the highest voltage of the hit at the codec input. With SENSITIVITY at maximum the curve rises fast at first and reaches 1 at 0.18 volts. In the middle it is almost straight, a little lower at the start, and reaches 1 at 0.21 volts. At minimum it stays low for a long time and reaches 1 at 0.25 volts. The same hit of 0.1 volts gets a strength of 0.73 at maximum, 0.35 in the middle and 0.13 at minimum. A band from about 0.2 volts marks where the diodes at the pad input flatten the wave, calculated with BAT85S diodes as the example. Calculated with the formula from the program and 6 dB of gain in the codec.](../images/sensitivity_bends_the_curve.svg)

At maximum a medium hit already gives a strong drum, but there is less difference between it and a hard one. At minimum most hits stay soft. Even a very hard one may not get the full strength, because with the diodes in my calculation 0.25 V at the codec needs about 17 V from the pad.

SENSITIVITY doesn't decide whether a hit is accepted, so it won't stop drums that nobody played.

### From strength to sound

![Two calculated charts. Left, the level of the drum against the strength of the hit. With AMP VEL at maximum it goes from 0 to 100 percent and gets there at a strength of 0.9. With AMP VEL at zero it is always 55 percent, and in the first version it was always 100 percent. The level is without the click. Right, the pitch in the first 120 milliseconds after the hit. A soft hit with a strength of 0.25 starts at 138 hertz, a medium one with 0.6 at 219 hertz and the hardest at 370 hertz, and all three fall to about 60 hertz. Calculated for PITCH at 60 hertz and PITCH DROP, PITCH VEL and DECAY in the middle.](../images/strength_to_loudness_and_pitch.svg)

With AMP VEL at maximum, the full level comes at a strength of 0.9, so the loudest drum doesn't need a perfect hit.

For the pitch I use two knobs. PITCH DROP sets how far the pitch falls at the start of every drum, and the strength changes it only a little: the softest hit still gets 65% of it. That alone was a small difference, so I added PITCH VEL, which adds a fall that depends only on the strength. On the chart, the soft and the hardest hit start at 138 and 370 Hz. With PITCH VEL at zero it would be 107 and 131 Hz.

## Why this way

Everything comes from one number, so the loudness, the pitch, the click and the light always agree about how hard the hit was. How much each part of the sound reacts is on the knobs. With AMP VEL at zero and PITCH VEL up, for example, all hits have the same level and the strength changes mostly the pitch.

There are two prices:

- **The drum starts later.** The program can't play before it knows the strength, so looking at 128 samples adds 2.9 ms on average (calculated).
- **Very light hits can disappear.** With AMP VEL at maximum there is no lowest level. A hit of 0.02 V gets about 4% of the full level with SENSITIVITY in the middle, and about 31% with SENSITIVITY at maximum (calculated). If your soft hits are missing, turn SENSITIVITY up or AMP VEL down.

## Check it on your bench

**Turn the mixer or the speaker all the way down before you start.** You need a pad that already works. [How do I connect a drum pad to an audio board?](17-connecting-a-drum-pad.md) has the wiring.

The steps are for RudeBox, in [the version from the branch `button-trigger-polarity`](https://github.com/jakubthedeveloper/RudeBox/tree/c9265a7), because only this one can print the whole wave. The settings are in `include/app_config.h`. Load the program with `pio run -t upload` and open the monitor with `pio device monitor -b 115200`.

### Does the program see the whole hit?

1. Set `LOG_PAD_WAVEFORM` to `true` and `TRIGGER_POLARITY` to `HitDetector::TriggerPolarity::Any`, and load the program.
2. Hit the pad once and wait several seconds. Printing stops the sound for about 2.5 s, and hits in that time are lost.
3. In the `#wave:` lines find the first number of 180 or more, without looking at the sign. Count from there to the highest one. If the top is flat, count to its beginning. 44 numbers are 1 ms.
4. Compare the result with `TRIGGER_VALIDATION_SAMPLES`, which is 128. If the top comes later, the program can miss it, so set a higher number. The drum will come later too, and the check for false hits uses the same number, so [test that check](18-hit-or-spike.md#check-it-on-your-bench) again.
5. Do the same with a soft and a hard hit.

If you write your own program, let it look for 10 ms after the hit begins and print the highest number so far after 1, 2, 3, 5 and 10 ms. It has to look at least until that number stops growing.

### Does the scale fit your hands?

1. Set `LOG_PAD_WAVEFORM` back to `false`, `LOG_TRIGGER_VALIDATION` and `LOG_AUDIO_PEAKS` to `true`, and load the program again. It prints many lines, so save them to a file and read them afterwards.
2. Set SENSITIVITY to the middle. Make ten soft hits, ten medium and ten hard ones, with a second between them.
3. For every hit find the report with `triggerAccepted:1`. The strength is `velocity`. The height is `validationMax` or the `rawPeak` just above the report, whichever is larger.
4. Compare the three groups. They should be clearly apart.

What the numbers tell you:

- **Every hit has `polarityRejected:1`.** The wave from your pad goes the other way than from my test button. Set `TRIGGER_POLARITY` to `Any`, as in the first test. This check is only in the version from the branch.
- **Soft and hard hits have similar heights.** Go back to the first test.
- **The heights of hard hits still grow, but the strength is always 1.** The scale ends too low. Set `PAD_INPUT_MAX` near your hardest hits.
- **The heights of all hard hits stop at almost the same number.** The protection diodes probably cut the wave. The program can't get that difference back, but [a smaller resistor in place of the 10 kΩ one](17-connecting-a-drum-pad.md#with-the-board) makes the hit lower, so that less of it is cut.

Set the flags back to `false` when you finish.

### How does it play?

1. With the volume still down, turn AMP VEL to maximum and SENSITIVITY to the middle. Play your hardest hits while you slowly bring the volume up, because these are the loudest. If you set the volume with soft hits, the first hard one can be a shock.
2. Play from the softest hit to the hardest. If the soft ones are missing, turn SENSITIVITY up. If everything is loud, turn it down.
3. Turn PITCH VEL up slowly and play the same hits again. The hard ones should start higher.

## Going deeper

**From height to strength.** This is the core of `mapVelocity()`, shortened:

```cpp
top      = lerp(11500, 8200, sensitivity);   // the hardest hit
bend     = lerp(2.2, 0.55, sensitivity);     // the shape of the curve
strength = pow(clamp01((peak - 120) / (top - 120)), bend);
```

`lerp` goes in a straight line from the first value to the second when the knob goes from 0 to 1, and `clamp01` keeps the result between 0 and 1.

| SENSITIVITY | Hardest hit | At the codec input | `bend` | A hit half as high |
|---|---|---|---|---|
| minimum | 11,500 | 0.25 V | 2.2 | about 13 [dB](glossary.md#db) quieter |
| middle | 9,850 | 0.21 V | 1.375 | about 8 dB quieter |
| maximum | 8,200 | 0.18 V | 0.55 | about 3 dB quieter |

The last column is calculated for AMP VEL at maximum and hits below the full level. With a `bend` of 1 it would be 6 dB, the same as in the wave from the pad. So SENSITIVITY also works like an expander at one end and like a compressor at the other.

**From strength to level.** `ampVel` is the knob from 0 to 1, and the result multiplies the wave of the drum:

```cpp
level = lerp(0.55, clamp01(strength / 0.9), ampVel);
```

For the hardest hits, the way from 55% to 100% is about 5 dB.

**From strength to pitch.** The result says how many [semitones](glossary.md#semitone) above PITCH the drum starts:

```cpp
semitones = pitchDropOctaves * lerp(0.65, 1.0, strength) * 12
          + pitchVelSemitones * strength;
```

PITCH DROP goes up to 4.5 octaves and PITCH VEL up to 36 semitones, which is three octaves. The pitch falls back to PITCH along the same curve that makes the drum fade, so DECAY sets the length of both. The pitch never goes above 8 kHz.

**The rest of the block.** The 128 samples can end in the middle of a block. The program already has the rest of that block, so it looks for the highest number there too. The drum is not later because of that.

**The light.** Its brightness follows the square root of the strength, which makes soft hits easier to see.

## Where this comes from

- RudeBox: [`hit_detector.cpp`](https://github.com/jakubthedeveloper/RudeBox/blob/main/src/hit_detector.cpp), from the height to the strength, and [`synth_voice.cpp`](https://github.com/jakubthedeveloper/RudeBox/blob/main/src/synth_voice.cpp), from the strength to the sound
- [`app_config.h`](https://github.com/jakubthedeveloper/RudeBox/blob/main/include/app_config.h), all the values
- The changes: [the first drum](https://github.com/jakubthedeveloper/RudeBox/commit/245713c), [8 samples](https://github.com/jakubthedeveloper/RudeBox/commit/a67f102), [the first AMP VEL](https://github.com/jakubthedeveloper/RudeBox/commit/ae921da), [the rest of the block, the higher scale, the 55% and PITCH VEL](https://github.com/jakubthedeveloper/RudeBox/commit/1aadb03), [128 samples](https://github.com/jakubthedeveloper/RudeBox/commit/1cadf1e), [printing the whole wave](https://github.com/jakubthedeveloper/RudeBox/commit/c9265a7), on the branch `button-trigger-polarity`
- [RudeBox README](https://github.com/jakubthedeveloper/RudeBox/blob/main/README.md#controls), what each knob does

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If your pad feels like an instrument now, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/19-from-a-hard-hit-to-an-expressive-sound.md>
