# A clip light: comparator or code?

> **In short:** My echo box has a red light that comes on when the voice is close to the loudest level the box can turn into numbers. An analog circuit could drive it, but I let the program do it, because the program already has the voice as numbers. The level at which it comes on is one number in the code, and there is no extra circuit to build or adjust. The light guards only the place where it looks.

## The question

DubVoxBox is my delay and reverb box for voice and melodica, built on an ESP32 (a small processor board). Its [GAIN](glossary.md#gain) knob sets how loud the voice goes in. If it's too low, the voice is close to the noise. If it's too high, the loudest notes get distorted.

A light marked CLIP helps to find the right place: raise GAIN until it comes on in the loudest parts only.

The question was what should switch it on. One way is a *comparator*, a small chip that compares two voltages and says which one is higher. The other way is a few lines of code.

## What is clipping

Every device has a ceiling, a level that it can't go above. When a wave is taller than that, its tops are cut off flat, and this is called *clipping*. You hear it as a harsh, crackling edge on the loudest notes. Turning the volume down later doesn't repair it, because the tops are already gone.

![Three example hits, calculated for the codec alone, because a stage before it can clip earlier. Each has the codec's ceiling at 0 dBFS and a line for the light at -3 dBFS, above and below the middle. The first hit peaks at -9 dBFS and the light is dark. The second peaks at -1.5 dBFS: the light is on and the wave is still whole. The third is 5 dB too loud: the light is on and its tops are cut off flat at the codec's ceiling.](../images/clip_light_before_the_ceiling.svg)

The ceiling here belongs to the *[codec](glossary.md#codec)*, the chip that turns sound into numbers and back. Levels are in [dBFS](glossary.md#dbfs), which means decibels below the largest number the codec can give. My light comes on at −3 dBFS, about 71% of the way up, so the codec still has a little room when you see it. The level at which it comes on is its *threshold*.

In my box the op-amp before the codec (the chip that makes the voice louder) has a lower ceiling, so it clips before the codec does. What that means for the light is in [Why this way](#why-this-way).

## Where the light looks

The codec gives the program 44,100 numbers a second, and the program compares every one of them with the threshold. It does this before the echo and the reverb, so a loud echo can't switch the light on.

![Signal path of the box. The voice goes through GAIN and splits. The upper path is analog: DRY switch, SUM, VOLUME, out. The lower path goes through two resistors that make it smaller, the codec input, the ESP32 with echo and reverb, and the codec output, which brings only echo and reverb to SUM. The light looks at the numbers between the codec input and the ESP32. The ESP32 drives the CLIP light, a red LED, from GPIO22 through 680 ohms to ground. The light comes on at about 2.4 V peak after GAIN, and GAIN itself clips at about the same level (both calculated). SUM has its own ceiling and is not watched.](../images/where_the_clip_light_looks.svg)

The parts around GAIN and SUM are described in [The little board between a microphone and an ESP32](11-board-between-microphone-and-esp32.md).

## Why it stays on for 150 ms

A peak can be over in a few [samples](glossary.md#sample), far too short to see. So the program keeps the light on for 150 ms after the last number above the threshold.

![Left: one top of a 1 kHz tone at -2 dBFS, drawn as single samples. Only 7 samples, 0.15 ms, are above the line at -3 dBFS. Right: how long the light is on. Without a hold about 10 ms, one round of the program. With the 150 ms hold of my box at least 150 ms. With a second peak 100 ms after the first at least 250 ms, because each peak starts the 150 ms again. Calculated.](../images/short_peak_long_light.svg)

On the box the light is dark at rest, comes on with a loud input and goes out shortly after. I also listened for a click in the sound when it switches, and there was none.

## Why this way

![Two ways to drive the light. Comparator, not built: the voice after GAIN goes to a comparator with a trimmer for the threshold, then to a resistor and a capacitor that keep the light on. To set the threshold you turn the trimmer and measure, the new parts are at least a chip, a trimmer, R and C, and the light still works if the program stops. Program, my box: the voice after GAIN goes through two resistors that lower the level, the codec and the ESP32, which are already in the box. To set the threshold you change one number, there are no new parts besides the LED, and the light can't be trusted if the program stops. The LED's own resistor is needed both ways. A block diagram, not a schematic.](../images/comparator_or_program.svg)

The codec and the processor were already there for the echo. The code also measures in the same numbers in which the codec clips, so −3 dBFS is exactly −3 dBFS. A comparator measures volts after GAIN. For the same threshold it would have to switch at about 2.4 V, which is also about where the op-amp starts to clip (both calculated). With so little margin I would have to set it by measuring, with a trimmer (a small screwdriver knob).

The price is that the light looks at one place only, and a dark light doesn't mean that everything before and after it is fine:

- The output of the op-amp starts to clip at about the level where the light comes on, the top of the wave first (calculated). I hear it too: when the light comes on, the voice is just starting to distort. So for the op-amp the light is not an early warning.
- Unless GAIN is close to its maximum, a very loud voice can be too much for the input of the op-amp while the light is still dark (calculated). Turning GAIN down doesn't help then, because the voice is already too big when it arrives. Move back from the microphone. [The page about the board](11-board-between-microphone-and-esp32.md) has more on that.
- Nothing watches SUM, where the echo joins the voice.

So if you hear distortion and the light is dark, believe your ears.

The distortion that starts with the light is not always a fault. It's one that I can use in the music, and the light shows me where it begins. If you want the voice to stay clean, set the threshold lower. In code that is one number to change.

### When a comparator is the better choice

This is general advice, I haven't built one for this box. I would choose a comparator when:

- there is no processor in the device,
- the place that can clip is one that the program can't see, like SUM in my box,
- the light has to work even when the program doesn't.

## Check it on your bench

This is for a light driven by your own code. **Turn the mixer and the headphones all the way down first**, because the test needs a loud, steady tone. **Check also what your codec's input can take**, because too much voltage can damage it. [Protecting an input without spoiling the sound](13-protecting-an-input.md) is about that.

1. Let the program print two numbers for each half second: how far the wave went up and how far it went down, both in dBFS. These are the highest and the lowest sample, the second one without its minus sign. You need both, because the top and the bottom of a wave can clip at different levels.
2. Turn GAIN down. Connect a tone generator, for example an app on a phone, with its volume at minimum, and send in a quiet, steady 1 kHz tone.
3. Raise GAIN slowly until the light comes on. If the knob reaches its end and the light is still dark, turn GAIN back down, make the phone a little louder and try again. When the light comes on, read the larger of the two numbers. It should be very close to your threshold. If it isn't, the code looks at a different place than you think, or it scales the numbers differently.
4. If you are sure that your codec's input can take it, raise GAIN a little more and watch both numbers. If both reach 0 dBFS, the codec is your ceiling. If one of them stops lower while the knob still has room to turn, something before the codec clips first, so set the threshold below that number.
5. Turn GAIN down, unplug the generator and connect the microphone, with the mixer still down. Set GAIN so that the larger number is just above the threshold when you clap loudly. You should see a clear blink. If the number is high enough and you see nothing, the light is on too briefly.

## Going deeper

**The code.** This is the same rule as in the box, written shorter. The program calls it for every block of 64 samples, where full scale is 1.0:

```cpp
constexpr float    THRESHOLD = 0.70794578f;  // -3 dBFS = 10^(-3/20)
constexpr uint32_t HOLD      = 6615;         // 150 ms at 44,100 samples a second

uint32_t sincePeak = HOLD;                   // start dark

bool clipLit(const float* in, size_t frames) {
    for (size_t i = 0; i < frames; ++i) {
        if (std::fabs(in[i]) > THRESHOLD) sincePeak = 0;
        else if (sincePeak < HOLD) ++sincePeak;
    }
    return sincePeak < HOLD;
}
```

The hold counts samples, so it needs no clock. The counter stops at `HOLD`, so a long silence can't make it overflow and light the LED by itself.

The project's tests run the real code on a computer. In 16-bit numbers, 23,198 lights it and 23,197 doesn't, both above and below zero. They also check the length of the hold, and that a voice just below the threshold keeps the light dark even with the effects very loud.

**From one core to the other.** The ESP32 has two cores (two processors in one chip). One handles the sound and must not wait for anything, so it only leaves a note after each block, every 1.45 ms: "lit". The other core reads the knobs every 10 ms, takes the note and switches the LED. That's why the light can stay on up to 10 ms longer than the hold. The reading has to be slower than the blocks, or it would sometimes find no note and the light would flicker.

**The numbers only mean something if the codec leaves them alone.** Automatic level control in the codec has to be off and its digital input volume at 0 dB. Otherwise the codec can clip while the program sees a smaller number.

**From dBFS to volts.** All of this is calculated from the datasheets, the part values and two voltages that I measured: the op-amp's supply of 8.85 V and its resting point of 4.90 V. I assume that its output stops 1.5 V before each end of the supply.

| Point | Peak voltage |
|---|---|
| Codec input at 0 dBFS (ES8388 with a 3.3 V supply and its input gain at 0 dB) | 1.41 V |
| Codec input at −3 dBFS | 1.0 V |
| After GAIN when the light comes on (the two resistors take 7.6 dB) | about 2.4 V |
| After GAIN when the op-amp clips the top of the wave | about 2.4 V |
| After GAIN when it clips the bottom too | about 3.4 V |
| Before GAIN, the highest peak that the op-amp's input is made for (TL074ACN) | about 0.9 V |

**The pin.** The LED is on [GPIO22](glossary.md#gpio). After a reset this pin floats until the program sets it, and on my board (ESP32 Audio Kit) the LED then glows dimly, because [another LED sits on the same pin](26-pin-already-taken.md#what-was-going-on). So the program makes it an output and switches the light off at the very start.

## Where this comes from

All in the public [DubVoxBox](https://github.com/jakubthedeveloper/DubVoxBox) repository:

- [Analog notes, section "CLIP LED"](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/analog/README.md#clip-led-decided-2026-12-17), the decision and the wiring, and the section "Levels" for the voltages
- [SPEC.md](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/SPEC.md), section 7: what the light should show
- [`clip_meter.cpp`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/lib/fx_core/src/effects/clip_meter.cpp) with the tests [of the meter](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/test/test_effects/test_clip_meter.cpp) and [of the whole box](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/test/test_panel/test_clip_indicator.cpp)
- [The task: the clip indicator](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tasks/T17-clip-indicator.md) and [the task: the CLIP LED](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tasks/D10-clip-led.md), with the check on the box

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If your box has a clip light now, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/15-clip-light-comparator-or-code.md>
