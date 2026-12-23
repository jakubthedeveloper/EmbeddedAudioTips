# My box makes a noise when I switch it on

> **In short:** My sampler hummed at power-on, probably because its output was open before there was any sound to play, not even silence. Now the output stays muted until a stream of pure silence is running, and only then it opens. If there is a speaker amplifier, it comes on last.

## What I heard

Samplotron, my sampler, hummed when it started.

If your box clicks while it plays, see [Clicks at the edges of a sound](04-clicks-at-the-edges.md).

## What was going on

Think of a stage with a door to the audience. You don't open the door while the band is still plugging in.

In Samplotron the door is the [codec](glossary.md#codec), the chip that turns numbers into sound and back. The numbers come from the ESP32 as a steady stream. Silence is a stream too, a long row of zeros, and that's not the same as no stream at all.

Samplotron opened the door too early. It set up the codec, opened the output and switched on the speaker amplifier straight away, but the audio stream started only when the first sample was played. In between, the codec was open with no data to play.

![Two timelines. Before: the codec opens long before the audio stream begins. Now: the codec stays muted while the stream starts with zeros, then it is unmuted, a speaker amplifier goes on, and the first sound comes last.](../images/noise_at_switch_on.svg)

## What worked

Open the door only onto silence:

1. Speaker amplifier off, codec muted.
2. Set up the codec, still muted.
3. Start the audio stream and fill it with zeros.
4. Unmute the codec.
5. If you use a speaker, switch its amplifier on now.

As code, with made-up names:

```cpp
muteCodec();
startI2s();     // the audio stream
writeZeros();   // silence
unmuteCodec();
```

Some codecs need the stream's clock before they accept settings. Then start the stream first and set up the codec second, still muted. RudeBox, my drum synthesizer, does it that way.

To find the mute on your chip, search its [datasheet](glossary.md#datasheet) for "mute" or "shutdown". It may be a setting (a [register](glossary.md#register)) or a pin.

Samplotron used to mute its codec only during the setup, but a mute helps only if it lasts until there is silence to play. Now the codec stays muted until the stream runs and the samples are loaded, and the hum is gone, confirmed on the device.

The codec can only mute what goes through it. If your device has an analog board after the codec, the mixer goes up last.

![A chain from the ESP32 to the codec, then an analog board, then the mixer. The mute in the codec stops what comes from the ESP32. Only the mixer keeps out a noise made by the output of the codec or by the analog board.](../images/what_a_mute_covers.svg)

### When the output opens on time and the start is still loud

A mute can't help when the program itself starts in a loud state. DubVoxBox, my echo and reverb box, could start with a burst of repeats and reverb before the knobs were even read, which I found with a computer test.

When the box starts, it tests itself. It turns every knob to maximum inside the program, sends two seconds of silence through the effects and checks that only silence comes out. Then the same effects went on to work, still set to maximum.

![Level of the effects over time. Before, the self-check runs at maximum and the effects slide down to zero after the box starts to play, so early sound gets echo and reverb. Now the effects are built again after the self-check and stay at zero until the knobs are read.](../images/fresh_copy_after_the_test.svg)

Now the box builds its effects again after the self-check. In the computer test, with every setting at zero, noise at the input gives exact silence from the first sample.

## Why this way

Samplotron can't play before its samples are loaded anyway, so it costs nothing to keep it muted until then. And if the audio fails to start, the output stays muted.

Later I moved the Samplotron output to [the headphone socket](08-speaker-terminals-are-not-a-line-output.md), which doesn't need the speaker amplifier, so now the amplifier stays off for good. DubVoxBox keeps it off too. RudeBox still uses it and switches it on as the last step.

## Check it on your bench

**Take your headphones off and turn the mixer or amplifier down before you switch on**, because a start-up noise can be loud. Raise the level a little at a time, and switch off and on again for each try.

| Try this | If you hear | Look at |
|---|---|---|
| Switch on with nothing at the input. Play nothing. | A hum that stops when the first sound plays | The codec is probably open before the stream runs |
| Switch on with a steady quiet sound at the input | A burst of effect that fades away | The program starts from the wrong settings |
| Hold the codec muted in the program and switch on | The noise is still there | It may come from the moment before your program runs, the codec's own power-up, an amplifier or an analog board |

## Going deeper

### The order in three projects

All three use the ES8388 codec on an ESP32 audio board. [I2S](glossary.md#i2s) is the connection that carries the audio stream.

| Step | Samplotron | RudeBox | DubVoxBox |
|---|---|---|---|
| 1 | amplifier off | I2S on | amplifier off |
| 2 | codec muted and set up | amplifier off | self-check, effects rebuilt |
| 3 | I2S on, [buffer](glossary.md#buffer) filled with zeros | codec muted and set up | I2S on |
| 4 | samples loaded | codec unmuted | codec muted, set up, unmuted |
| 5 | codec unmuted | amplifier **on** | send buffers filled with zeros, then audio |

RudeBox and DubVoxBox start I2S first because the codec needs the master clock (MCLK) during its setup. Samplotron sets the codec up first and starts I2S later. In all three, the unmute comes after the stream is running. In RudeBox and DubVoxBox the I2S driver is set to send zeros when the program has not delivered data in time (`tx_desc_auto_clear`, `auto_clear`).

### Starting the stream with nothing to play

Samplotron's mixer starts I2S when its first input begins, which used to mean the first sample. Starting I2S directly would have made the mixer start it a second time later. So the program begins one mixer input, stops it at once, and lets the mixer run:

```cpp
auto *startupInput = impl_->voices[0].stub;
if (!startupInput || !startupInput->begin()) return false;
startupInput->stop();
impl_->mixer->loop();  // Fill the output with silence before unmuting the codec.
```

### The mute on the ES8388

The mute is bit 2 of register `0x19`; change only that bit, because clearing the others caused a pop of its own, described in [Clicks at the edges of a sound](04-clicks-at-the-edges.md#going-deeper).

### Building the effects twice

```cpp
box.emplace(memory);                                       // build
const SilenceCheck result = feedSilence(*box, silenceMs);  // test, all knobs at maximum
box.emplace(memory);                                       // build again: this one plays
```

One test shows that the box that ran the check is not silent at first. Another shows that the rebuilt one is.

## Where this comes from

- Samplotron: the [start-up order](https://github.com/jakubthedeveloper/Samplotron/commit/969ee3b), the [mute bits and the confirmed hum fix](https://github.com/jakubthedeveloper/Samplotron/commit/7e71a89), the [amplifier kept off](https://github.com/jakubthedeveloper/Samplotron/commit/c7d32b2), and today's [codec code](https://github.com/jakubthedeveloper/Samplotron/blob/main/src/codec_es8388.cpp) and [documentation](https://github.com/jakubthedeveloper/Samplotron/blob/main/docs/documentation.md)
- DubVoxBox: the [rebuilt effects](https://github.com/jakubthedeveloper/DubVoxBox/commit/f854f50), [`main.cpp`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/src/main.cpp), [`audio_port.cpp`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/lib/fx_device_drivers/src/audio_port.cpp), the [device plan](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/DEVICE_PLAN.md) and the [analog notes](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/analog/README.md)
- RudeBox: [`es8388.cpp`](https://github.com/jakubthedeveloper/RudeBox/blob/main/src/es8388.cpp), [`application.cpp`](https://github.com/jakubthedeveloper/RudeBox/blob/main/src/application.cpp) and the [pop after silence](https://github.com/jakubthedeveloper/RudeBox/commit/6be0d1e)
- ES8388 datasheet (revision 5.0), Everest Semiconductor

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If your box switches on quietly now, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/05-noise-at-switch-on.md>
