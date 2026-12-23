# Keep the voice analog, make only the echo digital

> **In short:** In my echo box the voice stays analog all the way, and the processor sends out only the echo and the reverb. If it sent the voice too, that copy would come out 7.74 ms late (measured) and mix with the analog voice. Some tones would get louder and others quieter (calculated).

## The question

DubVoxBox is my delay and reverb box for voice and melodica, built on an ESP32 (a small processor board). At its output I need two things together: the *dry* sound, which is the voice as it is, and the *wet* sound, which is only the effects.

The effects are made by the processor, so the voice has to get there. But should the processor also send the voice back out?

In my box it doesn't. The voice splits in two after the GAIN knob, and only the echo and the reverb come back.

![Signal path of the box. Microphone, GAIN, then a split. The upper path is analog: DRY switch, SUM, VOLUME, output. The lower path goes through the ADC of the codec, the ESP32 with delay and reverb, and the DAC of the codec, and brings only echo and reverb to SUM.](../images/dry_and_wet_paths.svg)

The [codec](glossary.md#codec) is the chip that turns sound into numbers (ADC) and back (DAC). SUM is the place where both paths are added together.

## What was going on

The analog voice reaches SUM practically at once. The way through the codec and the processor takes 7.74 ms (measured with a program that only passes the voice through, with the same [buffers](glossary.md#buffer)), because the program collects sound in small packets and keeps a few of them waiting.

For an echo that doesn't matter, because it is supposed to be late. A plain copy of the voice is different, because it meets the same voice a moment later. If the two waves go up and down together, the tone gets louder. If one goes up while the other goes down, they cancel.

Which one you get depends on the note. In 7.74 ms the note G3 makes about one and a half swings, so its copy goes down when the voice goes up. Middle C makes two full swings, so its copy arrives in step. The pictures assume that the copy is not inverted, which means that the electronics don't turn the wave upside down on the way.

![Two tones, each with a copy 7.74 ms late and the sum of both, calculated for a copy that is as loud as the voice and not inverted. At 196 Hz, the note G3, the copy moves against the voice and almost nothing is left. At 262 Hz, middle C, it moves with the voice and the sum is twice as high.](../images/late_copy_two_tones.svg)

A sung note is a stack of many tones, so the note itself would not disappear. It would lose some of its tones and get more of others, and the next note would lose different ones.

If you draw this for all frequencies, you get a row of evenly spaced dips that looks like a comb, so it's called *comb filtering*.

![Calculated change of loudness from 0 to 1000 Hz with a copy 7.74 ms late and not inverted. If the copy is as loud as the voice, there are very deep dips at 65, 194, 323, 452, 581, 711, 840 and 969 Hz, 129 Hz apart, with peaks of +6 dB between them. G3 is next to a dip and middle C is on a peak. If the copy is 8 dB quieter, the dips are 4.4 dB deep and the peaks are +2.9 dB.](../images/late_copy_comb.svg)

The dashed line shows what would happen in my box if the program sent the voice too. The path through the processor is 8 [dB](glossary.md#db) quieter than the voice (measured with a test program), so the comb would be shallower, but some tones would still lose 4.4 dB.

## Why this way

The voice was already in the analog path, so the program must not send it a second time. That leaves the voice only one way out.

![Three ways to build an echo box. Voice analog and echo digital, as in my box: the voice comes out on time, there is no comb, and it plays on when the program stops. Voice on both paths: it comes out on time and again 7.74 ms later, which makes a comb, and the analog one plays on. Everything digital: no comb, but the voice is 7.74 ms late and stops when the program stops.](../images/one_way_for_the_voice.svg)

An all-digital box has one way out too, so it has no comb either. It's a fair choice if you can accept the other two answers in its row.

A late copy can also get in through a reverb. Many reverbs have a dry/wet mix and pass some of the voice through. In my box the reverb gets the voice, but it gives back only the reverb.

The analog path has its price:

- It needs [its own small board](11-board-between-microphone-and-esp32.md), with the gain, the sum and the volume.
- The program can't change the voice. TONE filters only the effects, and the limit that protects the effects from getting too loud doesn't protect the voice.
- It doesn't keep the noise of the processor out, because the echo wire still joins the voice at SUM. That is how [the hum from my own code](01-hum-from-my-own-code.md) got to the output.

## Check it on your bench

You can hear a comb without building anything. Turn the volume down first, because two copies together are louder than one.

1. Open a recording of a voice in an audio editor, for example Audacity, and make a second track with the same recording.
2. Turn both tracks down by 6 dB, so that the sum doesn't distort.
3. Add 0.008 s of silence at the start of the second track.
4. Play both, and mute and unmute the second track. It gets louder with both, but listen for a change in the tone of the voice.

To check that your own box doesn't send the voice twice:

1. Turn the level of every effect to zero. In my box these are SEND (how much voice goes into the delay) and SPACE (how loud the reverb is).
2. Switch off the analog voice. In my box this is the DRY switch.
3. Wait until the last echo is gone.
4. Speak into the microphone and watch the level meter of the mixer or the recorder, because you always hear your own voice in the room. The meter should not move with your voice. If it does, the voice has a second way out, through your program, a reverb mix or the codec itself.

The same goes for an effect connected to the [aux send](glossary.md#aux-send) of a mixer. The channel already carries the voice, so set the effect to 100% wet.

## Going deeper

**The code.** This is the loop that makes the effects, slightly simplified. The voice goes into the delay and into the reverb, and there is no line that adds `voice[i]` to the output:

```cpp
for (size_t i = 0; i < frames; ++i) {
    const float repeats = repeatTone.process(delay.process(voice[i]));
    const float reverb  = plate.process(repeats + voiceTone.process(voice[i]));
    wet[i] = output.process(repeats, reverb);
}
```

The project's tests run this code on a computer, feed it loud noise with SEND and SPACE at zero and expect exact silence.

**Where the dips are.** For a copy that is late by T, the first dip is at 1 / (2T) and the next ones are 1 / T apart. It works backwards too: if you see evenly spaced dips in a spectrum, 1000 divided by their distance in Hz gives the delay in ms.

| The copy goes through | Late by | First dip | Distance between dips |
|---|---|---|---|
| My test firmware with large buffers | 46.9 ms | 11 Hz | 21 Hz |
| The box | 7.74 ms | 65 Hz | 129 Hz |
| Only the codec | about 0.48 ms | about 1040 Hz | about 2080 Hz |

The delays come from measurements and the dips are calculated. The last row shows why a faster program would not cure it: the codec alone is late enough to put dips in the voice. All the numbers and pictures here assume that the copy is not inverted. If it is, the dips and the peaks change places.

**Where 7.74 ms comes from.** 320 [samples](glossary.md#sample) wait in the audio buffers, which is 7.26 ms at 44,100 samples a second, and the rest is the codec. How it was measured, and why I don't subtract it from the echo time, is in [How late is my echo?](35-how-late-is-my-echo.md)

**The codec's own shortcut.** The ES8388 can pass its input straight to its output without the processor. Bit 6 of register 39 (`0x27`) does this for the left channel, and bit 6 of register 42 (`0x2A`) for the right one. In my box both are 0.

## Where this comes from

All in the public [DubVoxBox](https://github.com/jakubthedeveloper/DubVoxBox) repository:

- [SPEC.md](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/SPEC.md), sections 4 and 5: the signal path and the reason for it
- [`wet_chain.cpp`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/lib/fx_core/src/effects/wet_chain.cpp), the loop that makes the effects, and [`test_silent_box.cpp`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/test/test_panel/test_silent_box.cpp), the tests for silence
- [Device notes](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/device/stage-2.md), for the 7.74 ms
- [Analog notes](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/analog/README.md), for the 8 dB, the 46.9 ms and the analog board
- [`codec_settings.cpp`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/lib/fx_device/src/device/codec_settings.cpp), the codec registers

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If this page helped you decide what to keep analog, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/10-keep-the-voice-analog.md>
