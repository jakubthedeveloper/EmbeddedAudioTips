# How do I protect an input without spoiling the sound?

> **In short:** Two clamp [diodes](glossary.md#diode) to ground protect the input of my drum synth, where the program only needs to know that I hit the pad and how hard. They would flatten every loud part of a voice (calculated), so in my echo box two resistors make the whole signal smaller instead. That protects the [codec](glossary.md#codec) only if you know the highest voltage that can arrive and choose the resistors for it.

## The question

RudeBox is my drum synthesizer, played from a pad. DubVoxBox is my delay and reverb box for voice and melodica, and I built it from a RudeBox. The board stayed the same, with an ESP32 (a small processor) and a *codec* (the chip that turns sound into numbers and back).

A codec input can be damaged by too much voltage. In both boxes something stronger stands in front of it. A drum pad gives more voltage the harder you hit it, and the microphone goes through an [op-amp](glossary.md#op-amp) (an amplifier chip) powered from 9 V, while the codec runs on 3.3 V. How that chip makes the voice bigger is in [The little board between a microphone and an ESP32](11-board-between-microphone-and-esp32.md).

The input already had its protection from the drum synth. Could the voice use it too?

## What was going on

The pad has two *Schottky diodes* to ground, called *clamps*. A diode is a one-way valve for current, and it opens only when the voltage is high enough. A Schottky diode opens early, at about 0.2-0.3 V. Two of them in opposite directions catch both halves of the wave.

A *voltage divider* is two resistors, one in the way of the signal (*in series*) and one from there to ground. The codec gets the voltage from the point between them. There is nothing that opens or closes, so loud and quiet parts get smaller in the same proportion.

![Two simplified circuits. For the drum pad, the pad tip goes through 100 kilohms to a point from which 10 kilohms and two Schottky diodes in opposite directions go to ground, and then through 100 nanofarads to LINE IN. The diodes are closed for a small voltage, open at about 0.2 to 0.3 volts and send the rest to ground. For the voice, the op-amp goes through 1 microfarad, plus side to the op-amp, and 12 kilohms to a point from which 15 kilohms go to ground, and then to LINE IN. The codec always gets about 42 percent, from a quiet voice and from a loud one. In both, the board's own capacitor stands between LINE IN and the codec. The capacitors block the steady voltage. Connect the divider on the LINE IN side of that capacitor, never straight to the codec pin. The pad's 1 nanofarad filter is left out. The diode voltage and the 42 percent, which includes the codec's own 20 kilohms, are calculated.](../images/clamp_and_divider_circuits.svg)

Now send a loud tone through both.

![Two calculated charts of a sine 2 volts high. With two clamps to ground it becomes almost a square wave, 0.25 volts high and flat on both sides. With the voltage divider it is 0.83 volts high and has the same shape. Both stay inside the limits of the codec input, plus and minus 1.95 volts. Calculated with 12 kilohms in series and the codec's 20 kilohms, and to ground two BAT85S diodes as the example on the left and 15 kilohms on the right. The limits are for an ES8388 codec on 3.3 volts with its input resting at 1.65 volts.](../images/clamps_or_divider_wave.svg)

Both protect the codec. But a wave with a flat top is a distorted wave, the same thing that a fuzz pedal does to a guitar. Quiet words would pass almost clean and louder ones would get rough. In my box the codec gets the voice to make the echo and the reverb, so every echo would repeat the distortion.

### Why the drum doesn't mind

Nobody listens to the signal from the pad. The program [looks for a hit](18-hit-or-spike.md), takes its highest point as [the strength](19-from-a-hard-hit-to-an-expressive-sound.md) and then makes its own drum sound.

![Calculated chart of two example hits. The hard one would reach about 0.5 volts at the codec without clamps. With clamps its top is flat at about 0.21 volts, which is also what the program takes as the hardest hit, so it counts as almost the hardest. The soft hit, 0.08 volts high, is almost the same with and without clamps. Calculated for RudeBox: 100 kilohms in series, 10 kilohms to ground, the codec's 20 kilohms and 6 dB of gain, BAT85S diodes as the example, SENSITIVITY in the middle.](../images/hit_with_a_flat_top.svg)

With the diodes from my calculation, the clamps open at about the voltage that the program takes as the hardest hit, so they cut mostly what it wouldn't use anyway.

## What I changed

I took the clamps out. The voice now goes to the codec through the divider, 12 kΩ in series and 15 kΩ to ground, with no diodes at all.

The analog voice that goes straight to the output doesn't pass through the divider. Why there are two paths is in [Keep the voice analog, make only the echo digital](10-keep-the-voice-analog.md).

## Why this way

The divider can be enough here because an op-amp can't give more voltage than its own supply, so there is a highest voltage to calculate with. Nobody can promise that for a drum pad, and there the clamps are the better choice, because they hold almost the same low voltage even after a very hard hit. The whole pad input, part by part, is in [How do I connect a drum pad to an audio board?](17-connecting-a-drum-pad.md)

My 12 kΩ and 15 kΩ also count on the op-amp stopping about 1.5 V before each end of its supply. If it can go all the way, they let through about 2.0 V, slightly over the limit of 1.95 V, and you need a smaller resistor to ground.

![Calculated chart of the highest voltage at the codec input against the highest voltage before the protection, both counted from rest. The limit is 1.95 volts. The two clamps stay at about 0.3 volts all the way. The divider rises in a straight line. If the op-amp stops 1.5 volts above ground, which is assumed, it pushes 3.4 volts and the codec gets 1.4 volts. If it goes all the way to ground, it pushes 4.9 volts and the codec gets about 2.0 volts, slightly over the limit. The limit is reached at 4.7 volts with the codec's own 20 kilohms, and at 3.5 volts without them. Calculated for 12 kilohms in series, 15 kilohms to ground, an op-amp that rests at 4.90 volts, BAT85S diodes as the example, and an ES8388 that is switched on, with a 3.3 volt supply and its input resting at 1.65 volts.](../images/how_far_the_divider_protects.svg)

My chip is a TL074ACN, and TI makes it in two versions under the same name. An older one typically stops at those 1.5 V and a newer one gets almost to the ends. So the 2.0 V are possible in my own box too, but only with GAIN turned far into distortion. [The clip light](15-clip-light-comparator-or-code.md) comes on at about half of the 4.9 V that this takes. These voltages are calculated.

So the divider protects only when:

- **It fits the source.** If you raise the supply of the op-amp, change the chip or connect something stronger, calculate it again.
- **Both resistors are in place.** With a bad joint at the 15 kΩ one, the box would still play. Only the echo and the reverb would get louder, by about 3.5 [dB](glossary.md#db) (calculated), and the codec could get more than its limit.
- **There is a [capacitor](glossary.md#capacitor) between the divider and the codec pin.** On my board, the ESP32 Audio Kit V2.2, it's already there behind the LINE IN jack, so connect the divider on the jack side. Straight on the pin, the resistor to ground would pull down the voltage at which the input rests, and the lower half of the wave could go below ground.
- **The codec has power.** Its upper limit is its own supply plus 0.3 V, so with the supply off almost nothing is allowed. Don't send a signal into a codec that is switched off.

The price is level. The divider takes away about 7.6 dB (calculated), so the echo comes back quieter than the voice.

Diodes that open only near the limits of the codec would leave a normal voice alone too. I left them out because I counted on the divider alone.

## Check it on your bench

### Hear what clamps do

This needs only a computer. **Turn the volume down first**, because distortion can sound louder than you expect.

1. Open a recording of a voice in an audio editor, for example Audacity, and normalize it to 0 dB, which raises it until the highest peak touches the top.
2. Use the Distortion effect with the type Hard Clipping. Set the clipping level to −15 dB, and the drive and the make-up gain to zero. In my calculation the clamps stop the wave about 15 dB below the loudest one the codec can record.
3. Compare it with the original, turned down until both are about equally loud.
4. Do the same with a single drum hit. The sound changes too, but you can still tell when the hit came, and that is what a trigger needs.

### Check a divider before you trust it

1. Find the highest voltage your source can give, counted from the point where it rests in silence. If you don't know how close your op-amp gets to its supply, count the whole way to the farther end. My op-amp rests at 4.90 V with a supply of 8.85 V, so the farther end is ground, 4.9 V away.
2. Find your limit. It is the distance from the voltage at which the codec's input rests to the *absolute maximum* in its datasheet, on the shorter side.
3. Multiply the highest voltage by the resistor to ground and divide by the sum of both resistors. This leaves out the codec's own input resistance, which only makes the result lower. The result has to stay under the limit. With the codec's resistance counted in, aim for the loudest level that it can record (a peak of 1.41 V for mine), because anything above that is distorted anyway. My own values don't pass this test: 4.9 V × 15 / 27 = 2.7 V. They count on the 1.5 V from above.
4. Switch the box off, unplug everything, USB too, and disconnect the wire from the divider to the codec. Measure the resistance between that end of the divider and ground. It should be close to the resistor to ground: I measured 14.69 kΩ for my 15 kΩ. If it's much higher or the meter shows no connection, that resistor or its joint is bad, so don't switch on. If it's much lower, look for a short or a wrong value.
5. Leave that wire disconnected and the microphone and the mixer unplugged. Plug the power back in, switch on, wait a few seconds and measure the steady (DC) voltage at the same point. In a circuit like mine a capacitor in front of the divider blocks the steady voltage of the op-amp, so it should be close to 0 V. If it isn't, check that capacitor first.
6. Switch off and unplug the power. Connect the wire on the jack side of the board's capacitor, never straight to the codec pin, then the microphone and the mixer. Turn the gain and the mixer down, plug the power in and switch on again. Bring the gain up slowly while you watch the level in your program.

## Going deeper

**Where ±1.95 V comes from.** The datasheet of the ES8388 allows an input between 0.3 V below ground and 0.3 V above the digital supply. With a 3.3 V supply and an input resting in the middle, at 1.65 V, this leaves 1.95 V each way. The 3.3 V and the 1.65 V are what I assumed for my board, not what I measured, so check them on yours. The signal reaches the codec through a capacitor, so in front of it the signal can swing below ground.

**Protected doesn't mean undistorted.** The codec records at most 1 V RMS, which is a peak of 1.41 V. Between 1.41 V and 1.95 V it's safe but already overloaded. If my op-amp stops 1.5 V before the end, the most that the codec gets, 1.4 V, is right at that edge.

**Where 3.4 V comes from.** The op-amp rests at 4.90 V and has a supply of 8.85 V (both measured). If its output stops 1.5 V from each end, the longest way is down: 4.90 − 1.5 = 3.4 V.

The 1.5 V comes from the [datasheet of the TL074](https://www.ti.com/lit/ds/symlink/tl074.pdf). For the older chip it gives 1.5 V as typical and 3 V as the most, on a supply of ±15 V and not on my 9 V. The newer chip gets within about 0.2 V of the ends, on a supply of 40 V. A TL074H always has the newer one inside. A TL074 without the H, my TL074ACN too, can have either.

**The divider.** The codec's input is about 20 kΩ to ground and works in parallel with the 15 kΩ, which together makes 8.6 kΩ:

```text
8.6 / (12 + 8.6) = 0.42        about -7.6 dB
```

**A smaller resistor to ground.** This is what the codec would get from an op-amp that goes all the way down, 4.9 V. All of it is calculated, and I built only the first row:

| To ground (12 kΩ in series) | With the codec's 20 kΩ | Without it | Level |
|---|---|---|---|
| 15 kΩ | 2.04 V | 2.72 V | −7.6 dB |
| 10 kΩ | 1.75 V | 2.23 V | −8.9 dB |
| 6.8 kΩ | 1.46 V | 1.77 V | −10.5 dB |

The datasheet gives the 20 kΩ only as a typical value, so the column without it is the careful one. There only 6.8 kΩ stays under 1.95 V. The price is an echo about 3 dB quieter than with 15 kΩ.

**The clamps.** The type of the diodes in RudeBox isn't written down, so the numbers here are calculated for a BAT85S, which has at most 0.24 V at 0.1 mA and 0.32 V at 1 mA. In place of my 15 kΩ resistor they would add this much distortion to a pure tone:

| Peak before the clamps | Peak at the codec | Distortion (THD) |
|---|---|---|
| 0.1 V | 0.06 V | 0.5 % |
| 0.2 V | 0.11 V | 2.6 % |
| 0.5 V | 0.18 V | 13 % |
| 2 V | 0.25 V | 28 % |

Clamps always need a resistor in front of them, because it limits the current when they open. For the pad it's 100 kΩ, so even 50 V would push only 0.5 mA through the diodes.

**The hardest hit.** RudeBox takes a peak of about 9,850 out of 32,768 as the hardest hit when the SENSITIVITY knob is in the middle. With the 6 dB of gain set in the codec, that is 0.21 V at its input. The knob moves it between 0.18 and 0.25 V.

## Where this comes from

- [RudeBox README](https://github.com/jakubthedeveloper/RudeBox/blob/main/README.md#pad-input-wiring), the pad input with the clamps, and [`app_config.h`](https://github.com/jakubthedeveloper/RudeBox/blob/main/include/app_config.h), the levels of a hit
- [DubVoxBox SPEC.md](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/SPEC.md), section 5: why the clamps could not stay
- [DubVoxBox analog notes](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/analog/README.md), sections "Protection", "Circuit" and "Levels" for the divider, and "Hum" for the measured supply
- ES8388 datasheet, revision 5.0, pages 30 and 31: the limits, the full level and the input resistance
- [TL074 datasheet](https://www.ti.com/lit/ds/symlink/tl074.pdf), SLOS080W, sections 5.7, 5.8 and 9.1.1: how close the output gets to the supply
- [BAT85S datasheet](https://www.vishay.com/docs/85513/bat85s.pdf), the voltage of the example diode

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If your input is safe now and still sounds good, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/13-protecting-an-input.md>
