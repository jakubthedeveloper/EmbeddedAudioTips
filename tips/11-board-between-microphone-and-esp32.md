# The little board between a microphone and an ESP32

> **In short:** My echo box needs something between the microphone and the ESP32, to make the voice bigger, to mix it with the echo and to set the volume. One chip with four amplifiers does all of it. Three of them handle the sound. The remaining one makes a steady voltage that the sound can swing around, and without it the other three wouldn't work.

## The question

DubVoxBox is my delay and reverb box for voice and melodica, built on an ESP32 Audio Kit (a small processor board with audio inputs and outputs). The voice stays analog all the way, and the processor makes only the echo and the reverb. The reason is in [Keep the voice analog](10-keep-the-voice-analog.md).

So something between the microphone and the ESP32 has to do this:

- make the voice bigger, with a knob
- send one copy of it to the ESP32 and keep the other
- add the echo to the voice
- set the volume of both and drive the cable to the mixer

All of this is on one small board with a TL074, a chip that holds four *[op-amps](glossary.md#op-amp)*. An op-amp is a ready-made amplifier, and a few resistors around it decide what it does.

![One chip with four amplifiers. Amplifier 1, REFERENCE, gives a steady 4.9 V to the other three. The signal goes from the microphone and DI box to amplifier 2, GAIN, and splits there. One way leads through the DRY switch to amplifier 3, SUM. The other goes to the codec and the ESP32, which make echo and reverb, and comes back to SUM. After SUM comes the VOLUME knob, then amplifier 4, OUTPUT, and the mixer through a DI box.](../images/one_chip_four_jobs.svg)

The [codec](glossary.md#codec) is the chip that turns sound into numbers and back. The first DI box makes the signal of the microphone about ten times bigger before it gets here, and [A DI box used backwards](12-di-box-used-backwards.md) is about that.

## 1. REFERENCE: a floor for the sound

This is the part that is easy to miss, because it carries no sound at all.

Sound in a wire is a voltage that swings above zero and below zero. My board runs from 9 V, so the chip has only [ground](glossary.md#ground) (0 V) and about 9 V. It can't make a voltage below ground, or even very close to it, so almost all of a wave that swings around 0 V would be lost.

The solution is to lift the sound. If it swings around a voltage near the middle of the supply, it has room in both directions.

![Two charts of the same tone, 2 V up and 2 V down, and a chip that runs between ground and 8.85 V. Around ground, almost all of the tone is outside the room of the chip's output and is lost. Around the reference of 4.9 V, the whole wave fits into that room, from 1.5 V to 7.35 V. The supply and the reference were measured, the room is calculated with a typical 1.5 V from each end, and the tone is an illustration.](../images/lift_the_voice.svg)

That middle voltage is called VREF, or *virtual ground*. For the sound it works like ground, because it stands still while the sound moves around it. A few resistors divide the supply, a [capacitor](glossary.md#capacitor) keeps the result quiet, and the first op-amp copies it, so that the other three can use it without pulling it down.

Virtual ground is not real ground. Don't connect it to the sleeve of a jack, to the metal box or to the ground of the ESP32 board.

### How the sound gets up and down again

The microphone and the mixer live around 0 V, and the chip lives around 4.9 V. Between them you need a part that lets the sound through and stops the steady voltage, and a capacitor does exactly that.

![The steady voltage under the voice drawn as two floors, 4.9 V and 0 V. From the input jack at 0 V the voice goes up through 100 nF to GAIN and stays at 4.9 V to SUM, with no capacitor between them. It goes down through 10 microfarads to the VOLUME knob at 0 V, up through 1 microfarad to OUTPUT at 4.9 V, and down through 10 microfarads to the output jack at 0 V. The way to the codec goes down through 1 microfarad and the way back goes up to SUM through 1 microfarad. 4.9 V was measured. 0 V comes from the circuit and was not checked at the codec's output. Resistors are left out, also the 12 k and 15 k that protect the codec.](../images/up_and_down_the_stairs.svg)

So when you see a schematic like this one, look at the capacitors in the path of the sound. Each one stands where the floor changes.

## 2. GAIN: make it bigger

The second op-amp makes the voice bigger. It compares its output with its input all the time, and the resistors tell it how much bigger the output should be. The GAIN knob is one of those resistors.

![Left, the gain stage. The input goes through 100 nF to pin 3, and 470 k ties pin 3 to the 4.9 V reference. The output, pin 1, goes back to pin 2 through 10 k. From pin 2, 3.3 k, the 100 k GAIN knob and 47 microfarads, plus to the knob, lead to ground. Right, the calculated gain: 1.1 times (0.8 dB) with the knob at 100 k, 1.2 times (1.5 dB) at 50 k, 1.75 times (4.9 dB) at 10 k and 4 times (12.1 dB) at 0. Small parts are left out.](../images/gain_knob_and_its_curve.svg)

Most of the gain is at one end of the knob's resistance. With an ordinary (linear) knob, half a turn would give only 1.2 times. A knob with a reverse-log scale may feel more even. These numbers are calculated. On the finished board I checked the knob by ear, and its range is good in use.

GAIN comes before the split, so one knob sets the level for the voice and for the effects.

It can't help if the voice is already too big when it arrives. The input of my TL074ACN takes about 0.9 V up and down. Close, loud singing through a typical DI box makes about 0.5 V, and a very loud voice right at the grille can go over the limit (all calculated). Then the only cure is less signal, so move back from the microphone.

## 3. SUM: out to the codec and back

After GAIN the voice goes two ways. An op-amp output is strong enough to feed both.

![The output of GAIN splits. The upper way goes through 22 k and the DRY switch to pin 6 of SUM. The lower way goes through 1 microfarad, plus to GAIN, and 12 k to the right LINE IN of the audio board, on the jack side of the board's own capacitor C13, with 15 k to ground. Echo and reverb come back from the left channel of the headphone socket through 1 microfarad and 20 k, plus of the capacitor to the 20 k, to the same pin 6. Pin 5 is at 4.9 V, and 22 k leads from the output, pin 7, back to pin 6. The voice comes out 1.0 times as big and the echo 1.1 times what comes back, calculated. In my box the echo path is 8 dB below the voice, measured. Never wire the point between 12 k and 15 k straight to the pin of the ESP32 module. Small parts are left out.](../images/two_ways_meet_at_sum.svg)

**On the way to the codec the voice has to get smaller.** This chip runs from 9 V and the codec from 3.3 V, so a loud voice could go over what the codec can survive. The resistors of 12 k and 15 k let through a bit less than half (calculated), so don't leave them out. They are enough only if the op-amp stops about 1.5 V before the ends of its supply, and [Protecting an input](13-protecting-an-input.md) shows how to check that for another op-amp and why I didn't use diodes.

Connect them to the right LINE IN, on the jack side of the capacitor C13 of the audio board. Never connect them straight to the pin of the ESP32 module, because the capacitor keeps the steady voltage of the codec's input where it should be.

**On the way back the echo meets the voice.** The op-amp holds pin 6 still at the reference voltage, so the two signals add up there without disturbing each other. Each one comes in through its own resistor, and that resistor sets how loud it is. The DRY switch cuts only the voice, and the effects still get it and play on.

The echo was once much too quiet. A smaller resistor, 3.6 k, made it loud enough, but it also raised the noise of the codec by about 16 [dB](glossary.md#db) (calculated). The real faults were elsewhere, and [The microphone hiding on my line input](14-microphone-on-my-line-input.md) tells how I found them. Now the resistor is 20 k. So if a signal is much quieter than you calculated, look for the place where it gets lost before you change the resistor.

## 4. OUTPUT: volume and the cable

The VOLUME knob comes after SUM, so it turns the voice and the effects together. The last op-amp stands behind it, so that the DI box and the cable don't load the knob. What such a knob can turn down and what it can't is in [Should the volume knob be analog?](16-analog-volume-knob.md)

![The output of SUM, pin 7, goes through 10 microfarads, plus to pin 7, to the top of the VOLUME knob, 10 to 50 k, whose other end is on ground. The wiper goes through 1 microfarad and 100 k, plus of the capacitor to the 100 k, to pin 9, and 100 k leads from the output, pin 8, back to pin 9. Pin 10 is at 4.9 V. Pin 8 goes through 10 microfarads, plus to pin 8, and 100 ohms to the output jack, with 100 k to ground. The wave leaves SUM upside down and the output stage turns it the right way up. Small parts are left out and the waves are an illustration.](../images/volume_then_output.svg)

SUM turns the wave upside down, because that is how this kind of adding works. The output stage turns it over once more, so the voice leaves the box the same way up as it came in.

## Why this way

The TL074 has exactly as many op-amps as I needed. Mine is a TL074ACN, in a 14-pin case that fits perfboard. The price is that its input works only from 4 V above ground (datasheet). That is why my reference is a bit above the middle of the supply. The newer TL074H goes lower, but it comes in smaller cases that need an adapter.

## Check it on your bench

You need a multimeter, set to DC volts. Keep the output unplugged from the mixer until step 5. Keep the audio board and the 5 V converter that feeds it unconnected until step 4, because the diode at the supply of this board doesn't protect them.

1. Use a socket for the chip and leave it empty. Switch on and put the red probe in the hole for pin 4 and the black one in the hole for pin 11. You should see about 9 V or a bit less, with no minus sign. A minus sign means that the wires to the two holes are swapped. If you see almost nothing, the adapter gives no power, or its plus and minus are reversed and the diode blocks them. Then move the red probe to the hole for pin 12, which should show a bit more than half of the supply.
2. Put the red probe back in the hole for pin 4. Switch off, unplug the adapter and leave the meter there until it shows less than 1 V, which takes about 10 to 15 seconds. Then put the chip in and check that its notch is at the end with pins 1 and 14.
3. Switch on and measure the pins with the black probe on ground. Touch one pin at a time, because a slip can join it to the supply. The reference should be a bit above half of what you read at pin 4, and most pins should be close to it. Pin 3 reads lower because the meter itself takes a little current through the 470 k resistor, so that's not a fault. If one of the outputs (pins 1, 7, 8 and 14) is close to 0 V or to the supply, switch off and look for a wrong connection around that op-amp.

![A TL074 from above, notch at the top, with the box on and no sound. Pin 4 is the supply, 8.85 V, and pin 11 is ground, 0 V. Pin 14, the reference, is 4.90 V and pin 6 is 4.86 V. Pins 1, 2, 5, 7, 8, 9, 10, 12 and 13 should be about 4.9 V. Pin 3 reads a bit lower. The supply, pin 14 and pin 6 were measured in my box, the rest is what the circuit should give. Touch one pin at a time, because a slip between pins 3 and 4 or 4 and 5 joins them to the supply.](../images/meter_on_the_tl074.svg)

4. Measure the point between 12 k and 15 k. It should be at 0 V after a few seconds. If it isn't, don't connect the codec, because the 1 µF capacitor in front of it may be the wrong way round or damaged. If it is, switch off, unplug, check the 15 k resistor as described in [Check a divider before you trust it](13-protecting-an-input.md#check-a-divider-before-you-trust-it), and connect the converter and the audio board. The point goes to the right LINE IN, on the jack side of C13, never straight to the pin of the module.
5. Turn GAIN, VOLUME and the mixer channel all the way down and connect the microphone and the mixer, each through its passive DI box. Switch the box on first and only then bring the mixer up, because the output may thump while the reference voltage rises.
6. Turn DRY on, bring VOLUME up slowly and speak. Then turn GAIN through its whole range. The voice should get louder without a jump, and with VOLUME at zero it should be gone. If it starts to howl, turn VOLUME down and move the microphone away from the loudspeaker.

## Going deeper

### All the values

The complete circuit is in the project: [the schematic](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/analog/analog-board.svg) and [the same circuit drawn around the 14 pins](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/analog/analog-board-dip14.svg), which is easier to follow with a soldering iron. These are the parts that my drawings leave out:

| Where | Part | Job |
|---|---|---|
| Supply | 1N5817 diode, 22 Ω, 220 µF (plus to the supply) and 100 nF to ground | Protects this board against reversed plus and minus, and filters the supply |
| REFERENCE | 10 k from the supply, 10 k + 3.3 k to ground, 47 µF from pin 12 to ground (plus to pin 12) | Sets the voltage and keeps it quiet |
| GAIN input | 1 k in series, 100 pF to ground | Keeps radio signals out |
| GAIN and SUM | 220 pF across the 10 k and the upper 22 k | Less gain far above hearing |
| OUTPUT | 22 pF across the 100 k | The same |

Put the 100 nF capacitor close to the chip. The 1 µF capacitors can be film ones, which have no plus and minus.

### The formulas

REFERENCE: 13.3 k / (10 k + 13.3 k) of the supply. From my 8.85 V this gives 5.05 V, and I measured 4.90 V. That is 3% lower, which is within the tolerance of 5% resistors.

Largest input: 4.90 V − 4 V = 0.9 V. The datasheet gives 4 V above ground as the lowest input voltage.

Largest output: 8.85 V − 1.5 V − 4.90 V = about 2.4 V up. The 1.5 V is a typical value from the datasheet, not a guaranteed one.

GAIN: 1 + 10 k / (3.3 k + knob). With the knob at 0 this is 1 + 10 / 3.3 = 4.

SUM: 22 k divided by the resistor at the input. For the echo 22 / 20 = 1.1, which is +0.8 dB.

The way to the codec: the input of the codec is about 20 k (datasheet) and it stands next to the 15 k, so together they are 8.6 k. That gives 8.6 / (12 + 8.6) = 0.42, or −7.6 dB. With SUM it makes about −7 dB for the whole echo path, and a measurement through the whole box gave −8 dB, even within 0.5 dB from 63 Hz to 16 kHz.

The 47 µF capacitor under the GAIN knob is there for the reference too. Without it the op-amp would also amplify the steady 4.9 V, and its output would hit the ceiling at higher gain.

## Where this comes from

All in the public [DubVoxBox](https://github.com/jakubthedeveloper/DubVoxBox) repository:

- [Analog notes](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/analog/README.md#analog-board-one-tl074): the circuit, the levels and the [codec path check](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/analog/README.md#codec-path-check-2026-12-18) with the measurements of the echo path
- [Building the device](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/building.md): the parts and the wiring
- [SPEC.md](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/SPEC.md), section 5: what the board has to do
- Commits: [the first design](https://github.com/jakubthedeveloper/DubVoxBox/commit/46b5a9b), [the echo resistor to 20 k](https://github.com/jakubthedeveloper/DubVoxBox/commit/4d437a4)

The limits of the op-amp come from the [TL074 datasheet](https://www.ti.com/lit/ds/symlink/tl074.pdf) (Texas Instruments).

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If your microphone and your ESP32 work together now, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/11-board-between-microphone-and-esp32.md>
