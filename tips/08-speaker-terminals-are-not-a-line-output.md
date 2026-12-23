# Can I connect the speaker terminals to a mixer?

> **In short:** No. On my audio board both contacts of a speaker connector are driven by an amplifier, so neither of them is ground, and the signal is made for a speaker. I take one channel of the headphone socket instead and send it through a [potentiometer](glossary.md#potentiometer) to the output jack.

## The question

Samplotron, my sampler, is built on an ESP32 Audio Kit, a small processor board with sound on it. It has one mono jack that goes to a mixer, but the board has no socket marked as a line output. There is a headphone socket, and there are connectors for a left and a right speaker.

The speaker connectors look handy, because each has two contacts and a mono jack also needs two wires. But they come after a pair of amplifiers, and the headphone socket comes before them.

![Two paths from the codec, the chip that makes the sound signal. The first goes to the headphone socket with left, right and ground, then through a volume potentiometer to the line input of a mixer. The second goes through two Class-D amplifiers on 5 volts to the speaker terminals, which have no ground, and then only to a speaker. GPIO21 held low switches the amplifiers off, and the headphone socket still works.](../images/headphones_or_speaker_terminals.svg)

## Why not the speaker terminals

### Neither contact is ground

An ordinary mono cable has one wire for the sound, on the tip of the plug, and one for *ground*, on the sleeve. Ground is the zero that both devices measure from, so it should stand still.

The speaker amplifiers on my board are *bridge-tied*, which means that a speaker hangs between two outputs. When one goes up, the other goes down, so the speaker gets twice the movement from the same supply. It works well for a speaker, because a speaker only feels the difference between its two wires.

![Two charts of voltage against the board's ground, as an illustration. At the headphone socket the tip moves around zero and the sleeve stays at zero. At the speaker terminals both contacts move in opposite directions, around a point halfway to the 5 volt supply, and ground is not on the connector.](../images/ground_or_second_output.svg)

A mixer expects a sleeve that stands still. **Never connect either speaker terminal to ground or to the sleeve of a cable.** If the box and the mixer also share ground some other way, for example through a USB cable, that sleeve shorts the amplifier's output to ground and can damage it.

Using one terminal and taking ground from another place on the board doesn't make it a line output either, because the signal itself is wrong for a mixer.

### The signal is made for a speaker

A Class-D amplifier saves power by switching its output fully on and fully off, very fast. The sound is hidden in the width of the pulses. A speaker is too slow to follow each pulse, so it moves with their average, and that is the music.

![Two charts, as an illustration. Above, one slow wave of sound. Below, the same wave at one speaker terminal: pulses that are fully on or fully off, wide where the wave is high and narrow where it is low.](../images/class_d_pulses.svg)

A mixer input would get the music together with what is left of this switching, and at a level meant to move a speaker. This can give you buzz, distortion and too much level.

## What worked

The headphone socket has what a mixer needs: the sound on one contact and a real ground on another. I use one channel and send it through the VOLUME *potentiometer* (a knob with three lugs) to the output jack. In DubVoxBox, my echo box, the VOLUME potentiometer is between 10 and 50 kΩ. If you wonder why it isn't a line of code, see [Should the volume knob be analog?](16-analog-volume-knob.md)

![Wiring. The tip of a stereo plug in the headphone socket goes to one outer lug of the volume potentiometer, the loud end. The middle lug, the wiper, goes to the tip of the output jack. The other outer lug, the quiet end, goes to the star point. The headphone sleeve, the ESP32 GND pin, the sleeve of the output jack and the minus of the isolator's 5 V output each have their own wire to the same point. The minus of the 9 V adapter does not go there. The star point is not connected to the metal box. The ring of the headphone plug is not connected.](../images/headphone_to_line_out.svg)

The right channel works just as well as the left, because my program sends the same mono sound to both. Use only one and leave the other unconnected:

- Don't join left and right, because they are two separate outputs and would push against each other.
- Don't take the sound between left and right. They carry the same signal, so there is no difference between them and you would get silence.
- Use a stereo plug in the headphone socket even for one channel. The long sleeve of a mono plug shorts the right channel to ground.

Why all the grounds meet in one place, the *star point*, and why it's not on the metal box, is in [One ground point, but not the metal box](07-one-ground-point-not-the-box.md). **This wiring is only for a low-voltage box with a separate adapter. If there is mains voltage inside, the metal case must stay connected to protective earth**, the safety wire of the mains plug.

## Why this way

**Could the speaker terminals be adapted?** It would take a filter for the switching, a way to lower the level and something to deal with the missing ground. The headphone socket takes the sound before the amplifiers, so there is nothing to repair.

**Why use all three lugs of the potentiometer?** With the third lug on ground it works as a *[voltage divider](glossary.md#voltage-divider)*, and the knob chooses a point between the full signal and ground. At the lowest position the output is connected to ground, so it's silent. With only two lugs it would be just a resistor in the way, and the sound would not go all the way down.

**What does it cost?** The output is mono, which is fine for my sampler. If your program plays in stereo, mix both sides into one before you use a single channel, or everything that is only on the other side will be missing.

## Check it on your bench

**Before you connect anything to a mixer, turn its channel down.** Then bring the level up slowly.

1. Find out which contacts are ground. Switch the board off, disconnect everything from it, USB too, and set a [multimeter](glossary.md#multimeter) to the continuity test (the one that beeps). Put a loose stereo plug into the headphone socket, because you can't reach the contacts inside. Hold one probe on a GND pin, then touch the sleeve of that plug and each speaker terminal with the other. Going by the schematic of my board, the sleeve should beep and the speaker terminals should not. If a contact doesn't beep, don't use it as the sleeve of a cable.
2. Check the potentiometer before you plug it into the board, with nothing in the output jack. Measure the resistance between the tip and the sleeve of the output jack and turn the knob. It should go from almost zero at the quiet end to the full value of the potentiometer at the loud end. If it's almost zero at the loud end, swap the two outer wires.
3. With the box still switched off, connect the headphone plug and the mixer. Then switch on and play something. If it's much quieter than the headphone socket alone, read [Where did my volume go?](09-where-did-my-volume-go.md)

## Going deeper

**Switch the amplifiers off.** On this board [GPIO21](glossary.md#gpio) controls both, and low means off. Nothing is connected to them in my box, so the program holds the pin low from the start:

```cpp
constexpr int PA_EN = 21;

pinMode(PA_EN, OUTPUT);
digitalWrite(PA_EN, LOW);   // speaker amplifiers off, headphones still work
```

If you start from somebody else's code for this board, check what it does with this pin. A test in the project checks that unmuting the sound never switches the amplifiers on.

**Read it from the schematic.** On the Audio Kit V2.2 each amplifier has two outputs, `VoP` and `VoN`, and they go through small filter parts to the two pins of a speaker connector (`LOP` and `LON`, `ROP` and `RON`). If both wires of a connector lead back to an amplifier, there is no ground on it. At the headphone socket `HPOL` and `HPOR` are the two channels and the sleeve goes to `AGND`, the ground of the audio part.

**No steady voltage.** The headphone outputs of the module leave through 22 µF capacitors, which let the sound through and block steady voltage. This is why the tip in the picture moves around zero. On the way to the speaker connectors there is no capacitor in series after the amplifiers.

**Level and load.** The data sheet of the [codec](glossary.md#codec) (ES8388) gives a full-scale output of 1 V RMS with a 3.3 V supply. Its user guide says that the output can drive 16 Ω headphones, so a potentiometer of 10 kΩ or more is an easy load.

## Where this comes from

- Samplotron: [audio output, grounding and power](https://github.com/jakubthedeveloper/Samplotron/blob/main/docs/documentation.md#audio-output-grounding-and-power), with the wiring table, and [`pins.h`](https://github.com/jakubthedeveloper/Samplotron/blob/main/include/pins.h)
- Commits: [amplifiers kept off, headphone output described](https://github.com/jakubthedeveloper/Samplotron/commit/c7d32b2), [the potentiometer wiring](https://github.com/jakubthedeveloper/Samplotron/commit/7abccdf), [the ground wiring](https://github.com/jakubthedeveloper/Samplotron/commit/a724d06)
- [The test](https://github.com/jakubthedeveloper/Samplotron/blob/main/test/test_codec_es8388/test_main.cpp) that keeps the speaker amplifiers off
- [Schematic of the Audio Kit V2.2](https://github.com/johnradford49/ESP32-Audio-Kit/blob/main/esp32-audio-kit_v2.2_sch.pdf) (a copy, not on the maker's own site)
- [Specification of the ESP32-A1S module](https://github.com/johnradford49/ESP32-Audio-Kit/blob/main/Specifications/esp32-a1s_v2.3_specification.pdf) (also a copy), for the capacitors, and the [ES8388 data sheet](https://www.armdesigner.com/download/ES8388_datasheet.pdf) for the level and its [user guide](https://dl.radxa.com/rock2/docs/hw/ds/ES8388%20user%20Guide.pdf) for the load
- DubVoxBox: [parts list](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/building.md), for the potentiometer value

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If this page kept your speaker terminals away from a mixer, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/08-speaker-terminals-are-not-a-line-output.md>
