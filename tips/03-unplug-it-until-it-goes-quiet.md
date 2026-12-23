# Unplug it until it goes quiet: where does the hum come from?

> **In short:** My box hummed and I had no idea which part was guilty. I took away one thing at a time until I got to one output, but on the way I believed three wrong conclusions. Change one thing, write down the whole setup, and repeat a test before you build on it.

## What I heard

DubVoxBox is my echo box for voice and melodica. It used to be quiet, and then I recorded a hum at the output.

The first question is always the same: what did I change since it was last quiet? I had fitted a smaller resistor where the echo joins the voice, which makes everything on that wire 15.7 [dB](glossary.md#db) louder (calculated), noise included. Why the echo was too quiet in the first place is in [The microphone hiding on my line input](14-microphone-on-my-line-input.md).

Here I look for the source by removing parts. The pitch of a hum is a good hint too, and that is described in [What is that hum?](02-what-is-that-hum.md).

## What was going on

Think of the box as a chain from the input to the mixer:

input -> GAIN -> SUM -> VOLUME -> mixer

The direct voice stays on this analog path the whole way. After GAIN a copy goes to the Audio Kit, a ready-made board with the ESP32 (the processor that makes the echo) and the [codec](glossary.md#codec) (the chip that turns sound into numbers and back), and the echo joins the voice again at SUM. How the analog part works is in [The little board between a microphone and an ESP32](11-board-between-microphone-and-esp32.md).

Each test cuts or silences one place. If the hum stops, it needed that part. If it stays, it can live without it.

![The box as a chain with eight numbered tests. The hum stopped only in test 4, at the ESP32, and in test 6, on the wire from the codec output to the sum. It stayed in the other six. In test 8 only a cable from the codec output to the mixer was connected.](../images/unplug_it_until_it_goes_quiet.svg)

## What I tried

The numbers match the diagram. I judged the results by ear, and test 3 from a recording.

| | What I changed | The hum | What it told me |
|---|---|---|---|
| 1 | Power bank instead of the mains adapter | stayed | it is not the adapter |
| 2 | Input shorted, then nothing plugged in | stayed | it is not the input cable or its source |
| 3 | No power to the chip that reads the knobs | stayed | that chip is not the only source |
| 4 | ESP32 held in reset (RST or EN button, not BOOT) | **stopped** | it needs the running program |
| 5 | No power to the analog board, and the Audio Kit on a power bank | still heard | the powered analog board is not the only way out |
| 6 | Wire from the codec output removed | **stopped** | it needs this wire, so the [ground](glossary.md#ground) is not the way out |
| 7 | Echo and reverb knobs at zero | stayed | most likely it is not in the digital sound |
| 8 | Codec output straight to the mixer, with the wire to SUM and the box output unplugged | there | it is not the analog board or its wiring |

### Wrong turn 1: "Shorting the input removes it"

Shorting an input means joining its signal contact to ground, so that nothing comes in. My notes said that this removed the hum, so the mixer and its cables became the suspects. But the output had been shorted instead.

![The box with its IN and OUT jacks and the mixer, twice. With IN shorted the hum is still there, so it is not the input cable. With OUT shorted there is silence, but that silences anything the box makes.](../images/shorted_input_or_output.svg)

So check which jack you are at.

### Wrong turn 2: "It grows with GAIN"

GAIN is at the start of the chain, so if it changes the hum, the hum should get in there or earlier. I went looking for a way into that first stage.

Then test 6 pointed at the codec wire, which joins the chain after GAIN. I turned the knob again, and this time only VOLUME changed the hum.

### Wrong turn 3: "100 Hz, so it is the mains"

I blamed the power supply for a 100 Hz tone that most likely came from my own program reading the knobs. The story is in [What is that hum?](02-what-is-that-hum.md).

## What worked

In the end it was one sentence: the hum comes from the Audio Kit while its program runs, and it leaves through the codec output. The cause and the fix are in [The hum that was my own code](01-hum-from-my-own-code.md).

## Check it on your bench

First the safety part. Pulling a wire with the amplifier up can make a very loud pop. **Turn the mixer down, take the headphones off your ears and switch the power off before you touch a wire.** This is the whole order:

![A loop of six steps: mixer down, headphones off your ears, power off, change one thing, power on, mixer up slowly. Then listen, write it down and go round again to put it back.](../images/one_safe_change.svg)

- Disconnect signal wires only, and leave the ground wires connected while anything is powered.
- Use one power supply at a time, with the voltage and polarity your device expects.
- Short only an **input**, with its source unplugged. Follow the wire first, because a shorted output misleads you and can damage the device.
- Never open mains-powered gear, even unplugged, because it can hold a dangerous charge. Never remove the safety earth from a plug to cure a hum.

Then the hunt. After each step put everything back and check that the hum returns.

- [ ] Note the power, the cables, every knob and what is in the input. Record half a minute of hum.
- [ ] Turn each knob, one at a time, and do it twice. A knob that changes the hum usually sits after the place where the hum gets in.
- [ ] Unplug the input, then short it with a spare plug whose tip and sleeve are joined. If the hum is gone, check the cable and the source.
- [ ] Swap the power for a battery or a power bank. Unplug the adapter first.
- [ ] Remove the extras one by one: screen, knob reader, lights. Unplug the whole module, not only its power wire. Without the knob reader the program may see any knob position, so keep the volume down.
- [ ] Hold the processor in reset with RST or EN, not BOOT. The power stays on, so turn the mixer down before you press and before you let go. If the hum is gone, it needs the running program.
- [ ] Disconnect the signal wires between boards, one at a time.
- [ ] Let the program send silence: turn every effect level to zero, or make the code send zeros. If the hum is still there, it is probably electrical, not in your sound code. A setting of the audio chip can also add noise, and [The chip setting that added noise](47-chip-setting-that-added-noise.md) shows how to test one.
- [ ] Listen straight at the suspect, with its usual wires to the rest unplugged, from a line or headphone output, never a speaker output. Use a line input on the mixer, with [phantom power](glossary.md#phantom-power) (48 V) off and the fader down at first.
- [ ] Repeat the tests your answer stands on.

## Going deeper

**A note for each test.** What else is worth writing down is in [Measured, calculated or guessed?](44-measured-calculated-or-guessed.md) For one test a few lines are enough, like this:

```text
Plugged in:        output to mixer channel 1, mains adapter, nothing else
Knobs:             GAIN full, VOLUME full, the rest at zero
Changed:           input shorted at the jack marked IN
I heard:           hum, same as before
Rules out:         input cable and source
Does not rule out: anything inside the box
```

**Why not BOOT?** On this board (Audio Kit V2.2) BOOT does not reset the ESP32. It interrupts the clock that the codec needs, while the program runs on. That is a different test.

**Why the whole module?** A chip without power can still draw current through its signal wires. In test 3 I cut only the supply.

**Smaller cuts** that did not change the hum:

- one of the ground wires to the ESP32 removed,
- the ground of J2 separated from the ground of the box, so a [ground loop](06-ground-loop-with-the-mixer.md) (two ground paths forming a ring) through J2 was not the cause,
- both channels of J2 driven by the firmware.

Don't copy the two ground cuts, for the reason in the safety list above.

## Where this comes from

- DubVoxBox: [docs/analog/README.md, section Hum](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/analog/README.md#hum-2026-12-20), with every test
- DubVoxBox: [docs/platform/FACTS.md](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/platform/FACTS.md), what the BOOT and RST buttons do
- [18ccc9b](https://github.com/jakubthedeveloper/DubVoxBox/commit/18ccc9b): the smaller resistor at SUM
- The notes as they changed during the hunt:
  - [73f7097](https://github.com/jakubthedeveloper/DubVoxBox/commit/73f7097): the hum "grows with GAIN"
  - [3ecb345](https://github.com/jakubthedeveloper/DubVoxBox/commit/3ecb345) and [3443ed3](https://github.com/jakubthedeveloper/DubVoxBox/commit/3443ed3): power bank, the wrong shorting test, suspicion falls on the mixer and cables
  - [37b5e76](https://github.com/jakubthedeveloper/DubVoxBox/commit/37b5e76): the shorting test corrected
  - [19d40cc](https://github.com/jakubthedeveloper/DubVoxBox/commit/19d40cc): the recording with the ADS7830 unpowered
  - [893ac7a](https://github.com/jakubthedeveloper/DubVoxBox/commit/893ac7a): silence with the ESP32 in reset
  - [1a66505](https://github.com/jakubthedeveloper/DubVoxBox/commit/1a66505): the analog board without power
  - [f5e21ae](https://github.com/jakubthedeveloper/DubVoxBox/commit/f5e21ae): silence without the codec output wire
  - [4808755](https://github.com/jakubthedeveloper/DubVoxBox/commit/4808755): SEND and SPACE at zero
  - [e74a1f1](https://github.com/jakubthedeveloper/DubVoxBox/commit/e74a1f1): GAIN checked again
  - [cc41ddb](https://github.com/jakubthedeveloper/DubVoxBox/commit/cc41ddb): listening straight at J2

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If you found the part that hums, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/03-unplug-it-until-it-goes-quiet.md>
