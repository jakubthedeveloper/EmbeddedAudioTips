# How do I connect a drum pad to an audio board?

> **In short:** Don't plug a drum pad straight into a [line input](glossary.md#line-level), because a hard hit can give more voltage than the input can take. In my drum synth two resistors make the hit smaller, two [diodes](glossary.md#diode) cut off what is still too much, and two capacitors take the shortest spikes and any steady voltage. You can test it all with a 9 V battery and a meter before you connect it.

## The question

RudeBox is my drum synthesizer. I hit an electronic drum pad, and the box plays a sound that it calculates itself. It runs on an ESP32 Audio Kit V2.2, a ready-made board with a small processor and a *[codec](glossary.md#codec)* (the chip that turns sound into numbers and back).

The pad goes to LINE IN, the input made for a phone or a music player. For the program the hit is then a very short sound, 44,100 numbers a second, so it sees the whole shape of the hit and not only that something happened.

But a pad is not a phone. Many pads have a piezo inside, a disc that makes a voltage when it bends, and the harder you hit it, the more it gives. So what has to stand between the pad and the board?

## What worked

I use six small parts, and together they do five jobs.

![Circuit of the pad input. The pad tip goes through 1, 100 kilohms, to the signal wire. From there three branches go to ground: 2, 10 kilohms; 3, 1 nanofarad; 4, two Schottky diodes in opposite directions. The signal then goes through 5, 100 nanofarads, to LINE IN, right channel. The pad sleeve goes to ground, which is also the ground of the board. 1 lets only a little current through. 2 makes the hit smaller, together with 1. 3 takes the shortest spikes. 4 cuts off what is still too much, up and down. 5 lets the hit through and blocks a steady voltage. Never connect a pad straight to LINE IN.](../images/pad_input.svg)

The *tip* is the end of the pad's plug and carries the signal. The *sleeve* is the long part of the plug behind it, and it goes to ground, the common zero of the whole box.

### Too much voltage: the resistors and the diodes

The two resistors leave about one sixteenth of the hit (calculated). That keeps the codec safe up to about 21 V from the pad, or 31 V if you count on the codec's own resistance. But I can't know the highest voltage that a pad will ever give, so I don't count on the resistors alone.

The diodes set the ceiling. A diode is a one-way valve for current that opens only above a certain voltage, and a *Schottky diode* opens early. There are two, because the signal from a pad swings both above and below zero.

![Calculated chart of the voltage at the codec input against the voltage from the pad, up to 50 volts. The codec's limit is 1.95 volts. Straight from the pad the limit is passed at 1.95 volts: never do this. With the resistors only it is passed at about 31 volts. With the resistors and the diodes the voltage stays at about 0.3 volts even at 50 volts from the pad. Calculated for 100 kilohms in series, 10 kilohms to ground, the codec's 20 kilohms and BAT85S diodes as the example. The limit is for an ES8388 codec that is switched on, on 3.3 volts, with its input resting at 1.65 volts. With the power off almost nothing is allowed, so switch the box on before you play.](../images/pad_voltage_and_the_limit.svg)

All this counts only while the box is on. With the power off the codec can take almost nothing, so switch the box on before anybody hits the pad.

The diodes need the 100 kΩ in front of them, because it limits the current when they open. Without it, everything that the pad can give would go through them.

### Spikes: the 1 nF

A [capacitor](glossary.md#capacitor) to ground takes fast changes and leaves slow ones alone. This one is small, so it takes only the very fast ones.

![Calculated bars of how much height is left after the 1 nanofarad capacitor. A spike of 1 microsecond: 15 percent. 5 microseconds: 55 percent. 20 microseconds: 96 percent. A pulse of 1 millisecond: 100 percent, and a drum hit lasts even longer. The program has to sort out the longer spikes. Calculated for square pulses too small to open the diodes, with 100 kilohms, 10 kilohms and the codec's 20 kilohms.](../images/what_the_1_nf_takes.svg)

So don't count on it to stop false hits. A longer spike looks like a hit to this circuit, and [telling a hit from a spike](18-hit-or-spike.md) is a job for the program.

### Steady voltage: the 100 nF

A capacitor in the way of the signal lets only changes through. You can see it with a push button in place of the pad, one that connects 5 V to the pad input. The voltage is there for as long as you hold the button, but in my box the codec got only a short pulse up when I pressed it and a short pulse down when I let go. Each was over within about 20 ms, with a weaker swing the other way after it.

A drum hit is nothing but change, so it passes.

## Why this way

**Why cut the hit off, if that changes its shape?** Because nobody listens to it. The program needs to know that I hit the pad and how hard, and then it makes its own sound. For a voice the same diodes would be a bad idea, and [How do I protect an input without spoiling the sound?](13-protecting-an-input.md) shows why.

**Why both resistors and diodes?** With the 100 kΩ and the diodes alone the codec would be safe too, but the diodes would already cut much softer hits. The 10 kΩ makes the hit smaller first, so there is more room between a soft hit and the ceiling.

The price is at the top. When the diodes cut, a hard hit and a very hard one look almost the same to the program. What it does with the strength that is left is in [From a hard hit to an expressive sound](19-from-a-hard-hit-to-an-expressive-sound.md).

## Check it on your bench

### Before you connect it

Build the circuit on a small board of its own. Solder everything except the diodes, and leave the wire to LINE IN disconnected. Unplug the box, USB too, and unplug the pad.

![Circuit of the test and three readings. A 9 volt battery stands between the pad tip and the pad sleeve, and a meter set to DC volts between the signal wire, after the 100 kilohms, and ground. The black probe stays on ground. Diode A has its bar to ground, diode B has its bar to the signal. The wire to LINE IN is disconnected and the box is unplugged. 1, no diodes yet, plus to the tip: about 0.8 volts, the resistors are fine. 2, diodes in, plus to the tip: about 0.2 volts, diode A works. 3, battery turned round, plus to the sleeve: about minus 0.2 volts, diode B works too. Reading 1 isn't about 0.8 volts: stop, and don't put the diodes in. Still 0.8 volts in 2: diode A doesn't conduct, or it sits the wrong way round. Still minus 0.8 volts in 3: the same for diode B. 0.00 volts: a short, or no contact. Calculated for a 9 volt battery, 100 kilohms in series, 10 kilohms to ground and BAT85S diodes; a large Schottky diode can read well under 0.2 volts.](../images/battery_test_of_the_diodes.svg)

1. Do the first reading. **If it isn't about 0.8 V, stop and don't put the diodes in.** This is the only reading that shows a missing 10 kΩ, and with the 100 kΩ bridged the battery would sit straight across a diode.
2. Take the battery off, solder the diodes in and do the other two readings. The stripe on a diode is the side with the bar in the drawing.
3. With the battery on, move the red probe to the free end of the 100 nF. It should show zero, or fall to zero from about 0.2 V in a few seconds. If the voltage stays, replace that capacitor.

| Wrong reading | What it means |
|---|---|
| 1: about 9 V | the 10 kΩ is missing or not connected, or the 100 kΩ is bridged |
| 1: about 8.2 V | the two resistors are swapped |
| 2 or 3: about 0.5 V, plus or minus | an ordinary diode, not a Schottky |
| 2: still 0.8 V, or 3: still −0.8 V | that diode doesn't conduct, or it sits the wrong way round |
| any: 0.00 V | a short, or no contact at the battery or the 100 kΩ |

Don't connect the board until all of them are right. A box with a diode missing plays normally until somebody hits the pad too hard.

### With the board

1. Take the battery off. With the box still unplugged, connect the free end of the 100 nF to LINE IN and the ground of your circuit to the ground of the board. My program listens to the right channel. If you use the LINE IN jack, take a stereo plug, because a mono one connects the right channel to ground. Right is normally the ring, the middle contact. Before you put the plug in, find the wire that beeps with the ring on the meter.
2. Turn the mixer or the amplifier down, plug the pad in, and then the power. Don't hit the pad before the box is on.
3. Look at the numbers before you look for a sound. [My first program for this box](https://github.com/jakubthedeveloper/RudeBox/tree/423ea72) does only that. It is for the same board with the ES8388 codec, and it replaces the program that is on it now. Download that version (its README is in Polish), run `pio run -t upload` in its folder and open the [serial monitor](glossary.md#serial-port) at 115200. It prints the highest level about 172 times a second, as `>peak:123`, and the Teleplot program can draw it as a graph.
4. Hit the pad softly and then harder. The number should jump with every hit and be higher for a harder one. RudeBox takes anything from 180 up as a possible hit, and about 10,000 as the hardest.

| What you see | What to do |
|---|---|
| Nothing moves | Check the pad's cable, the joints of the 100 nF and the channel. To try the other channel, change `INPUT_CHANNEL` in `src/main.cpp` of the first program to `AudioInput::Channel::Left`. |
| Medium and hard hits give almost the same number | The diodes cut them. With 4.7 kΩ in place of the 10 kΩ the hits below the ceiling spread out more. The ceiling stays, because the diodes set it. If it is well under 10,000, lower `PAD_INPUT_MAX` in RudeBox's `include/app_config.h`. |
| Even a hard hit gives only a few hundred | First check that the two capacitors aren't swapped, because the battery test doesn't show it. The 100 nF is marked 104 and the 1 nF 102. If they are right, your pad is weak. 22 kΩ in place of the 10 kΩ gives about 1.5 times more (calculated), and for the rest lower `PAD_INPUT_MAX`. Leave the diodes in. |
| It jumps when you touch the board and not the pad | On this board it can be [the board's own microphone, which shares the line input](14-microphone-on-my-line-input.md#the-same-microphone-in-a-drum-synth). |

**If you change the 10 kΩ**, test the diodes again while it is out:

1. Unplug the box, USB too, and the pad, and disconnect the wire to LINE IN.
2. Take the old resistor out and repeat readings 2 and 3. They should still be about 0.2 V and −0.2 V. Almost 9 V, plus or minus, means a dead or missing diode.
3. Take the battery off, measure the new resistor and solder it in. Then connect the wire to LINE IN again.

There is also a version of RudeBox for a push button, on the branch `button-trigger-polarity`. It plays only when the wave goes the right way, so for a pad set `TRIGGER_POLARITY` to `Any` there. [One press, two drums](18-hit-or-spike.md#one-press-two-drums) tells why.

## Going deeper

**One sixteenth.** The codec's input is about 20 kΩ to ground and works in parallel with the 10 kΩ, which together makes 6.67 kΩ:

```text
6.67 / (100 + 6.67) = 0.0625        1/16, about -24 dB
```

Without the codec it is 10 / 110, one eleventh. That is why the battery gives 0.8 V in the first reading, and why 21 V is the careful limit for the resistors alone: the datasheet gives the codec's 20 kΩ only as typical.

**The current.** At 50 V from the pad the 100 kΩ lets through about 0.5 mA.

**The diodes.** The type of mine isn't written down, so everything here is calculated with a BAT85S as the example. It has at most 0.24 V at 0.1 mA and 0.32 V at 1 mA. Where the 1.95 V comes from is in [the page about protecting an input](13-protecting-an-input.md#going-deeper).

**The 1 nF.** It charges through all three resistances in parallel, 100, 10 and 20 kΩ, which is 6.25 kΩ:

```text
6.25 kΩ × 1 nF = 6.25 µs        a low-pass filter at about 25 kHz
```

The codec takes a sample every 23 µs, so a spike that this filter clearly weakens is shorter than one sample.

## Where this comes from

- RudeBox: [README.md, section Pad input wiring](https://github.com/jakubthedeveloper/RudeBox/blob/main/README.md#pad-input-wiring), the circuit
- RudeBox: [`app_config.h`](https://github.com/jakubthedeveloper/RudeBox/blob/main/include/app_config.h), the levels of a hit
- RudeBox: commit [423ea72](https://github.com/jakubthedeveloper/RudeBox/commit/423ea72), the first program, which only shows the level
- RudeBox, the branch `button-trigger-polarity`: [README.md, section Trigger polarity](https://github.com/jakubthedeveloper/RudeBox/blob/c9265a7/README.md#trigger-polarity), the test with the button, and [`app_config.h`](https://github.com/jakubthedeveloper/RudeBox/blob/c9265a7/include/app_config.h), the polarity setting
- [RudeBox build guide](https://jakubthedeveloper.github.io/RudeBox/), the direction of the diodes and the right channel on a stereo plug
- ES8388 datasheet, revision 5.0, pages 30 and 31: the limits and the input resistance
- [BAT85S datasheet](https://www.vishay.com/docs/85513/bat85s.pdf), the voltage of the example diode

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If your drum pad plays now, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/17-connecting-a-drum-pad.md>
