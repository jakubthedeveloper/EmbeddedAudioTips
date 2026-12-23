# The microphone hiding on my line input

> **In short:** The echo in my box had lost most of its high tones. They got lost at the [line input](glossary.md#line-level), because the audio board has its own microphone on the same pin. I had taken that microphone off long before, but its small parts were still there and let the high tones leak to ground. Removing one [capacitor](glossary.md#capacitor) brought back about 14 dB at 4 kHz (measured).

## What I heard

DubVoxBox is my echo box for voice and melodica. The direct voice stays analog, and a copy goes to an ESP32 Audio Kit V2.2. This is a ready-made board with the processor and the *codec* (the chip that turns sound into numbers and back).

The echo was much too quiet. To measure it, I loaded a test program that only delays the sound by a quarter of a second, so I could record the echo apart from the direct sound and compare them. The setup is in [Letting AI hear the device](41-letting-ai-hear-the-device.md). At 1 kHz the echo was 35 [dB](glossary.md#db) below the direct sound, and by my calculation it should have been about 7 dB below.

It was also uneven. Low tones were about 27 dB down and high tones about 38 dB, and the high tones are where you hear the consonants of a voice.

## What was going on

The board has two microphones of its own, and I use neither. One of them, MIC2, is joined to the line input inside the module that holds the ESP32 and the codec. The program can't separate them, because the codec gets both on one pin.

The microphone itself had been off the board since the start of the project, but the tiny parts around it were still there.

![Simplified circuit of the right channel. My signal goes through 12k, with 15k to ground, into LINE IN and through C13 to the module pin LINEINR. Inside the module it is joined to the pin MIC2N, and both go to one codec input. From MIC2N a capacitor, most likely C20, and the resistors R44 and R45 lead to ground, and high tones leak away there. Removing that capacitor was the fix. The microphone MIC2 had been removed long before.](../images/mic_parts_on_the_line_input.svg)

A capacitor lets high tones through more easily than low ones. Here it opened a side way to ground for exactly the tones that I was missing. My signal comes through a 12k resistor, so it is too weak to hold its level against such a leak.

## What I tried

I started at the wrong end, at the output, and worked my way back to the input.

![The path of the echo with five numbered tests: direct voice, 12k resistor with 15k to ground, LINE IN, codec and ESP32, mixing point. 1: a smaller resistor, 3.6k, at the mixing point made the echo loud enough by ear, but it hides the loss and adds noise. 2: driving both output channels changed nothing. 3: the signal was much weaker after the 12k than before it, so the loss is at the input. 4: with the power off an ohmmeter showed 14.69k from LINE IN to ground, so the 15k resistor is fine, but capacitors don't show in this test. 5: with the ESP32 in reset the signal at LINE IN was just as weak, so it is not the program.](../images/where_the_echo_got_weak.svg)

The first test looked like a repair. I put a smaller resistor, 3.6k instead of 22k, where the echo joins the voice, and the echo was finally loud enough. But it made everything on that wire 15.7 dB louder (calculated), also the noise of the audio board and [the hum that I then had to hunt](03-unplug-it-until-it-goes-quiet.md).

After the second test I looked for something that takes more from high tones than from low ones. A capacitor to ground does that, and in the board's schematic I found the parts of the missing microphone, right on my input. That was only a suspicion, so I went on testing.

The third test agreed with it. I listened along the path with an audio probe, and the signal got much weaker right in front of the line input.

The fourth test can't see such a fault. An ohmmeter measures with a steady voltage and capacitors block that, so the meter saw only my 15k resistor.

The fifth one showed that my program had no part in it. What was left was the microphone's parts.

## What worked

I removed three capacitors from the group next to MIC2, one at a time, and measured after each.

![Three measured curves of the echo against the direct sound, from 31 Hz to 16 kHz. 1, at the start: -26.9 dB at 31 Hz, -35.1 at 1 kHz, -38.4 at 4 kHz. 2, with a new 20k resistor at the mixing point and the first capacitor removed: -9.8, -18.7 and -22.0, louder but with the same slope. Removing the second capacitor changed nothing. 3, with the third capacitor removed: -8.5, -7.9 and -8.1, a flat line. A dashed line shows the expected level, about -7 dB, calculated. The capacitors belong to the microphone MIC2, which is missing in this box.](../images/echo_level_after_each_step.svg)

There were two faults. Before the second curve I had also replaced the 3.6k from the first test with 20k. That is almost the original 22k, so its value explains less than 1 dB of the rise. The other 16 dB or so came back equally for all tones, so the first fault was probably the old resistor at the mixing point or its solder joint. A capacitor at the input doesn't do that.

The second fault was the slope, and that was the microphone. It disappeared with the third capacitor.

The 20k also makes the noise and the hum of the audio board 14.9 dB quieter than the 3.6k did (calculated).

## Why this way

I could have left the microphone's parts alone and made the echo louder later in the path. But then the lost high tones stay lost, and the noise gets louder too.

The other way is a stronger signal in front of the line input. The less resistance on the way, the less the leftover parts can take:

![Bars of the level lost at 4 kHz to the parts of the microphone, by the resistance in front of LINE IN. 100 ohms, for example a phone: about 0.5 dB. 1k: about 4 dB. 6.7k, my box with its 12k and 15k: about 14 dB, and 13.9 was measured. 10k: about 16 dB. Calculated with 90 nF and 1.7k in series to ground, a model fitted to my measurements.](../images/when_the_mic_parts_matter.svg)

So if you plug a phone into LINE IN, you may never notice. With resistors ten times smaller, 1.2k and 1.5k, my box would lose about 3 dB instead of 14 (calculated). But they are a heavier load for the [analog board](11-board-between-microphone-and-esp32.md) in front of them, and the microphone's parts would stay on my input.

Removing the capacitor cures the cause, and my box never uses that microphone anyway. The price is that MIC2 can't be used again unless the parts are soldered back.

## The same microphone in a drum synth

RudeBox, the drum synthesizer that my echo box was built from, showed the same connection in a different way. It listened to a pad on the line input, and a touch on the microphone could play a drum, because it reached the same pin as a hit on the pad.

I switched off the microphone supply in the codec and the unused left input, and a touch could still do it. The wires are joined before the codec, so no setting separates them.

Removing only the microphone cures the touch. It doesn't bring back lost high tones, because for that the capacitor has to go.

Drums that nobody played can have other causes too, and [A hit or just a spike?](18-hit-or-spike.md) shows how the program refuses most of them.

## Check it on your bench

Do these checks before you think about soldering. Take your headphones off and turn the mixer down first.

**1. Are the two pins joined on your board?** Unplug everything, USB too, and the battery if one is connected. Set a [multimeter](glossary.md#multimeter) to continuity (the beep) and touch the module pins LINEINR and MIC2N, which are 21 and 14 in the V2.2 schematic. A beep means that the microphone shares your right line input. For the left one it's LINEINL and MIC2P, 22 and 15. There are several versions of this board, so don't skip this step.

For the next two checks you need a program that prints the input level. DubVoxBox has [one for the ES8388 codec](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tools/codec_check/main.cpp). Plug the board in again, run `pio run -e codec_check -t upload` in the project's folder and open the serial monitor at 115200. It prints `in_rms` and `in_peak` in dB for the right channel. It replaces the program on your board, so load yours again afterwards. It also plays the input on the output, so keep the headphones off.

**2. Does the microphone still react?** This one is for boards with MIC2 in place. Watch the input level. Touch something grounded to get rid of static, then touch the edge of the board and after that the microphone. If only the microphone moves the level, it is live on your input. If both do, look for a loose cable or a bad ground first.

**3. Do high tones get lost?** Play 100 Hz and then 4 kHz at the same level through the circuit that you really use, and compare `in_rms`. Start low, because [the input can be damaged](13-protecting-an-input.md) by a strong signal, and go up until both tones are well above the level in silence. A cheap multimeter is no help here, because many of them don't measure 4 kHz correctly.

- Both the same within about 1 dB: the input is fine. After the repair mine was flat within 0.5 dB from 63 Hz up.
- 4 kHz clearly weaker: switch off, unplug your circuit from LINE IN and connect a phone or a laptop there instead, with its volume low. Switch on again and play the same two tones. If they are equal now, something at the input is loading your circuit. It can be the microphone's parts, or a capacitor to ground in your own circuit. If 4 kHz is still weaker, check the source and the filters in your program.

**Never connect a mixer or an amplifier board straight to LINE IN for this test.** Their signal can be too strong for the codec, and the resistors in front of it are its protection.

### If you decide to remove the capacitor

**This can ruin the board.** The parts are a millimeter or so long, and if you pull before the solder has melted, the copper pad comes off with the part. If you have never removed such small parts, practice on a dead board or ask somebody who has. You also lose MIC2. The other microphone, MIC1, has its own pins.

1. Unplug everything, USB and battery too, and take a sharp photo of the area.
2. Find the right part with the meter. Hold one probe on the MIC2N pin and touch the ends of the small capacitors next to MIC2 with the other. One that beeps at one end hangs on your line input. If more than one does, check their other ends against ground. The one whose other end doesn't beep with ground leads to the microphone (C20 in the schematic).
3. Heat both ends at the same time, with two soldering irons or hot tweezers, and lift the part only when it moves freely.
4. Look for solder between the pads. Before you plug the board in, check with the meter that there is no steady beep between 3.3 V and ground. Keep the mixer down when you switch on.
5. Repeat the test with the two tones before you remove anything else.

On my board it was the top capacitor in the middle column of the group left of MIC2. The first two that I removed were the two lowest in the same column, and they made no difference to the high tones. [This photo](https://community.home-assistant.io/t/esp32-a1s-audio-kit-for-voice-assistant/568301/18) shows a board with the same layout, where MIC2 is the microphone on the right. The red marks on it show a different repair, so don't follow them.

## Going deeper

**Where the slope is.** I also read the level at the codec input itself, with single tones. It fell by 11.9 dB from 63 Hz to 4 kHz, almost as much as the whole echo path (12.6 dB). So everything after the codec was flat, and the fault had to be in front of it. After the repair the 1 kHz tone was 10.7 dB louder there.

**The parts.** My signal leaves the 12k and 15k [divider](glossary.md#voltage-divider) with a resistance of about 6.7k. A capacitor of 60 to 90 nF in series with 1.6k to 2.2k to ground fits the measured slope. In the schematic that is the path C20, R44, R45, but it gives no values, and I didn't confirm the number of the removed part. The chart of sources uses 90 nF and 1.7k.

**What the program can't do.** This is how RudeBox powers only the right line input (ES8388 codec):

| Register | Value | Meaning |
|---|---|---|
| `0x0A` | `0x50` | use the inputs LIN2 and RIN2, where LINE IN is connected |
| `0x03` | `0xA9` | left input, left converter and microphone supply off |

MIC2N is on RIN2 too, so it comes along.

## Where this comes from

- DubVoxBox: [docs/analog/README.md, section Codec path check](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/analog/README.md#codec-path-check-2026-12-18), with every measurement
- DubVoxBox: [docs/building.md](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/building.md), how to prepare the board
- DubVoxBox: [tools/codec_check.py](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tools/codec_check.py), the measuring script, and [tools/codec_check/main.cpp](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tools/codec_check/main.cpp), its program for the board
- The steps as commits:
  - [18ccc9b](https://github.com/jakubthedeveloper/DubVoxBox/commit/18ccc9b): the smaller resistor at the mixing point
  - [77367c6](https://github.com/jakubthedeveloper/DubVoxBox/commit/77367c6): both output channels driven, first suspicion of the microphone
  - [488f815](https://github.com/jakubthedeveloper/DubVoxBox/commit/488f815): the microphone is off, its parts are not
  - [863708c](https://github.com/jakubthedeveloper/DubVoxBox/commit/863708c), [29fd0ba](https://github.com/jakubthedeveloper/DubVoxBox/commit/29fd0ba), [93ce1fa](https://github.com/jakubthedeveloper/DubVoxBox/commit/93ce1fa): the probe, the ohmmeter and the reset
  - [bf44806](https://github.com/jakubthedeveloper/DubVoxBox/commit/bf44806), [5ce7cde](https://github.com/jakubthedeveloper/DubVoxBox/commit/5ce7cde), [5f918f2](https://github.com/jakubthedeveloper/DubVoxBox/commit/5f918f2): the measurements after each capacitor
- RudeBox: [README.md, section ESP32-A1S input limitation](https://github.com/jakubthedeveloper/RudeBox/blob/main/README.md#esp32-a1s-input-limitation) and [src/es8388.cpp](https://github.com/jakubthedeveloper/RudeBox/blob/main/src/es8388.cpp)
- Others with the same board: [Phil Schatzmann's search for the input bug](https://www.pschatzmann.ch/home/2021/12/15/the-ai-thinker-audiokit-audio-input-bug/), where a comment names the capacitors C19 and C20

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If your line input got its high tones back, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/14-microphone-on-my-line-input.md>
