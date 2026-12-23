# Knobs that stand still: why does a value tremble when nobody touches the knob?

> **In short:** The program sees a knob as a number, and that number trembles by one step even when nobody touches the knob. A filter makes the trembling smaller, and a dead zone, which ignores very small changes, holds the value still as long as the trembling is no bigger than the zone. If the knob only matters when a note starts, the dead zone can wait and jump. If you hear the knob while the sound is playing, let the value follow the knob and glide.

## What I saw

DubVoxBox is my delay and reverb box for voice and melodica. An ESP32 (a small processor board) reads its knobs a hundred times a second. In a one-minute test nobody touched the panel, and the readings still moved, by one step up or down at most.

One step sounds like nothing, but on some knobs it is enough to move the pitch. The TIME knob goes from an echo of 50 ms to one of 1.5 seconds in 255 steps, so each step changes the time by 1.3 %. My echo works [like a tape](33-delay-time-like-a-tape-machine.md), where a change of time bends the pitch of the repeats, here by up to about 23 cents. That is almost a quarter of a [semitone](glossary.md#semitone) (calculated).

## What was going on

A knob is a *potentiometer*, a part that gives a voltage between zero and full, depending on where you turn it. A *converter* turns this voltage into a number. Mine is a separate chip, the ADS7830, on [two wires of its own](22-knobs-on-their-own-bus.md), and it has only 256 numbers, from 0 to 255. When the voltage lies close to the border between two numbers, a tiny bit of electrical noise is enough to flip the reading from one to the other.

Each knob has a small filter made of two parts, a resistor and a [capacitor](glossary.md#capacitor), which stops fast noise before the converter. The rest is up to the program.

## Three ways to calm it down

**Averaging.** My first knob test for RudeBox, my drum synthesizer, took 16 readings and printed their average. That is steadier, but it takes time. In DubVoxBox one reading of all eight inputs takes about 3 ms (measured), so eight of each would take over 20 ms, and I read the knobs every 10 ms.

**A filter in the program.** This is not a filter for sound, it works on the position of the knob. Instead of taking each new reading as it is, the value moves only a part of the way towards it. This needs one reading at a time. The trembling gets smaller, but it doesn't stop (calculated).

**A dead zone after the filter.** The program keeps the old value until the change is big enough. With trembling as small as mine the value then stands still (calculated).

![Three charts of 100 readings with nobody touching the knob. The readings jump between 127, 128 and 129. After RudeBox's filter alone the value still wanders by less than half a step. With a filter and a dead zone, in both boxes, it is a flat line. Calculated, with made-up readings that have the spread measured in DubVoxBox.](../images/knob_at_rest.svg)

RudeBox works this way. When I built DubVoxBox I didn't copy it, because of what this dead zone does while the knob is turning.

## What worked

The dead zone in RudeBox waits until the change reaches two steps and then jumps there. On the PITCH knob such a jump is about 45 cents, almost half a semitone (calculated). A drum can live with that, because it takes its pitch at the moment of the hit and a knob doesn't change a note that is already sounding. Only the SHAPE knob does.

An echo is different. It keeps sounding while I turn TIME, so every jump would bend the repeats.

DubVoxBox has the same two things in the opposite order, and its dead zone doesn't jump. Think of a ring around a finger: the finger can tremble inside without moving the ring, but when it moves on, it pulls the ring along. The filter comes last and rounds off what is left.

![Signal path. In both boxes: knob, 680 ohms in series and 100 nF to ground against fast noise, ADS7830 converter with numbers from 0 to 255. Then in RudeBox the filter, 12 percent of the way at each reading, and after it the dead zone, which waits for 2 steps and jumps. In DubVoxBox first the dead zone, which follows 1 step behind the reading, and then the filter, which glides there in 160 ms.](../images/knob_two_orders.svg)

![Two charts of half a second of a slow turn, ten seconds from end to end. In RudeBox the value stands and then jumps by two steps, about every 80 ms. In DubVoxBox it climbs in small steps, less than half a step of the converter each, and stays about two steps behind the readings. Calculated, without noise.](../images/knob_turned_slowly.svg)

The program also printed the finished value, the one that goes to the sound. In that minute, five of the six knobs gave a steady value in the printout. TIME showed both 0.98 and 0.99, so it moved at least once, and a move of one step is enough for that.

The project's tests run the same code on a computer with trembling readings, at 25 positions of the knob. After the first second the value doesn't change at all.

So if a knob only matters when a note starts, the simple version from RudeBox is enough. If you hear the knob while the sound is playing, use the one that follows and glides.

## The two ends

A knob turned all the way down should give exactly zero, or you may still hear a little of an effect that should be off. A dead zone can spoil this. The value in RudeBox can stop up to two steps before the end, because the rest of the way is too short to count as a change.

![Two charts of the end of a turn that takes five seconds. The readings reach 255 and stay there. In RudeBox the value stops 1.7 steps short in this example, and never more than two steps. In DubVoxBox it arrives exactly at the end. Calculated, without noise.](../images/knob_at_the_end.svg)

In DubVoxBox the dead zone always stops one step behind the reading, so I let that place, one step before the end, count as the end. The simpler idea was to treat only the readings 0 and 255 specially. A calculation showed that a knob resting right next to the end would then tremble forever.

## What it costs

- **Time.** After a very fast turn the value needs 160 ms in DubVoxBox and about 0.2 seconds in RudeBox to get almost all the way (calculated). On TIME this is the smaller part of the wait, because the echo itself takes about 0.3 seconds to glide to a new time.
- **Steps.** DubVoxBox loses two of its 255 steps at the ends. When you turn a knob back, the first two steps do nothing, which is less than one percent of its travel.

## Check it on your bench

Turn the mixer down first, because a program that prints a lot can make gaps in the sound.

1. For each knob let the program remember the lowest and the highest reading, and the lowest and the highest finished value (the one that goes to the sound, 0 to 1). Print them once a second. Give the finished value four digits after the point, because one step of 255 is only 0.004:

   ```cpp
   Serial.printf("knob %d: reading %d to %d, value %.4f to %.4f\n",
                 knob, readingMin, readingMax, valueMin, valueMax);
   ```

2. Set the knobs somewhere in the middle, wait a second, clear what the program remembered and don't touch anything for a minute.
3. Look at the readings. In my box they stay within one step up or down. If one knob moves much more, unplug the box and check that knob's wires, ground and capacitor, then plug it in again and repeat. An input with nothing connected wanders by itself, so leave it out. A socket for a pedal needs one resistor against that, see [How does my box know that no pedal is plugged in?](21-expression-pedal.md)
4. Look at the finished values. The lowest and the highest should be the same, or one step apart if the value moved once. If they are further apart, but the readings are fine, make the dead zone one step wider and repeat.
5. Do the same with the knobs close to each end, and then at the ends. There the value should be exactly 0 and exactly 1. With a dead zone like the one in RudeBox it can stop a little short.
6. Take the printing out of the program and keep the mixer low. Play a long sound and turn a knob that changes pitch or time, from end to end in about ten seconds. **Don't use feedback, [gain](glossary.md#gain) or volume for this**, because they can get very loud. If you hear stairs, the value jumps, and [a glide inside the sound](32-knob-without-zipper-noise.md) takes them away. Then turn the same knob fast. If the sound comes too late after your hand, make the filter faster.

## Going deeper

**RudeBox**, for every reading of a knob. The program asks for one every 5 ms, but it looks only once per block of sound, so it is about every 6 ms:

```cpp
filtered += 0.12f * (reading - filtered);
if (fabsf(filtered - used) >= 2) used = filtered;
```

**DubVoxBox**, every 10 ms, written shorter than in the project:

```cpp
if (reading > held + 1)      held = reading - 1;   // pulled up
else if (reading < held - 1) held = reading + 1;   // pulled down

float position = std::clamp((held - 1) / 253.0f, 0.0f, 1.0f);
used = position + (used - position) * 0.75f;
if (std::abs(used - position) < 1e-6f) used = position;  // arrive exactly
```

For a dead zone of `H` steps instead of one, write `H` in place of each `1` next to `reading` and `held`, and `255 - 2 * H` in place of 253. With another converter, write its highest number in place of 255, and choose `H` from the trembling you measured: if the readings move by up to 3 steps to each side, `H` is 3.

In both, `used` is what goes to the sound, and the very first reading is taken as it is, so the value doesn't glide up from zero at power-on. If the converter doesn't answer, both boxes keep the last value instead of taking a zero.

**The number 0.75** depends on how often you read. It is `exp(-ln(100) * 10 / 160)`, where 10 is the time between readings and 160 the time to get 99 % of the way, both in ms. If you change one of them, calculate it again.

**Why 160 ms.** Noise makes a slow turn less even than on the diagram. This is the largest jump between two readings on a ten-second turn with noise, from a calculation with 200 random runs:

| Filter time | Largest jump, in steps |
|---|---|
| 80 ms | 1.40 |
| 120 ms | 1.07 |
| 160 ms | 0.87 |
| 200 ms | 0.74 |

I wanted it below one step, and 160 ms was the fastest of these that gives it.

**The resistor and the capacitor.** The resistor of 680 ohms stands between the knob and the converter, and the capacitor of 100 nF goes from the converter's input to ground. Together they let through what is slower than about 2.3 kHz. With a 10 k knob in the middle its own resistance adds to that, and the limit falls to about 500 Hz (calculated). That is far faster than a hand can turn a knob.

**The same 3.3 V for the knob and the converter.** The converter compares the knob with its own supply, and the knob gets the same supply. If it rises a little, both rise together and the number stays the same.

**Reading the knobs can be heard too.** The hum of DubVoxBox had a 100 Hz tone in it, which fits a hundred readings a second. That story is in [The hum that was my own code](01-hum-from-my-own-code.md).

## Where this comes from

- RudeBox: [`synth_control_input.cpp`](https://github.com/jakubthedeveloper/RudeBox/blob/main/src/synth_control_input.cpp) and [`app_config.h`](https://github.com/jakubthedeveloper/RudeBox/blob/main/include/app_config.h), the filter and the dead zone, and [README, "Potentiometer wiring"](https://github.com/jakubthedeveloper/RudeBox/blob/main/README.md#potentiometer-wiring)
- RudeBox: [263e234](https://github.com/jakubthedeveloper/RudeBox/commit/263e234), the version with 16 readings
- DubVoxBox: [`knob_conditioner.cpp`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/lib/fx_core/src/controls/knob_conditioner.cpp) and [its tests](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/test/test_controls/test_knob_conditioner.cpp)
- DubVoxBox: [the task: control conditioning](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tasks/T11a-control-conditioning.md), with the reasons and the calculation behind 160 ms
- DubVoxBox: [measurements on the device](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/device/stage-2.md), "Knobs at rest"

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If your knobs stand still now, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/20-knobs-that-stand-still.md>
