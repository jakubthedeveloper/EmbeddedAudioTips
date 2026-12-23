# What is that hum? Read its pitch

> **In short:** A steady hum repeats at a fixed rate, and so does the thing that makes it. Record the hum, find its frequency and compare it with everything in your device that repeats. It gives you suspects, not proof: I first blamed the [mains](glossary.md#mains) for a 100 Hz hum that most likely came from my own code reading the knobs.

## What I heard

DubVoxBox, my delay and reverb box for voice, hummed at its output. It could be the power supply, a cable or the code, so I recorded it and checked which frequencies were in it.

## What was going on

Hertz (Hz) means "times per second", so something that happens 100 times a second can leave a 100 Hz tone in the sound. An audio device is full of jobs like that. Mine handles sound in small packets (blocks) of 64 [samples](glossary.md#sample) and reads the knobs every 10 ms, and the mains has its own rhythm too.

![Three lanes over 40 milliseconds. An audio block every 1.45 ms gives 689 Hz. A knob reading every 10 ms gives 100 Hz. The 50 Hz mains wave has two peaks in each wave, so it gives 50 and 100 Hz. The pitch alone can't tell the knobs from the mains.](../images/jobs_that_repeat.svg)

In North America the mains gives 60 and 120 Hz. If you have a display, it is one more job that repeats, and [redrawing less of it](23-screen-without-flicker.md) also makes that job shorter.

Two small sums turn these into frequencies:

```text
audio block:    sample rate / block size    44100 / 64 = 689 Hz
anything else:  1000 / time in ms           1000 / 10  = 100 Hz
```

A tone often brings harmonics, which are tones at 2, 3 and 4 times its frequency. So 689 and 1378 Hz are one suspect, not two.

![A measured spectrum from 60 to 1600 Hz with two families of peaks. One is at 100, 200, 300, 500, 600 and 900 Hz, all multiples of 100. The other is at 689 and 1378 Hz, one twice the other. Smaller peaks are more multiples of 100, and mixes such as 689 + 100.](../images/two_families_of_tones.svg)

*A later recording of the same hum.*

If you play an instrument, your ear can help (calculated, with A = 440 Hz). 689 Hz is F5, the top line of the treble clef, a quarter of a [semitone](glossary.md#semitone) flat. 100 Hz is G2, the bottom line of the bass clef, a third of a semitone sharp, and 50 Hz is the G below it.

## What I tried

The first recording had two strong groups: 689 Hz with 1378 Hz, and 100 Hz with 200 and 300 Hz. The first one matched my audio block. I put the second one down to the mains, because the box ran from a mains adapter and 100 is twice 50.

Then I started to check it. The hum was still there on a power bank instead of the adapter. When I cut the power to the chip that reads the knobs, the recording had almost no 100 Hz. When I held the processor in reset (stopped, but still powered), the hum was gone completely, so the mains alone did not make it.

Only then I noticed that my code reads the knobs every 10 ms, and that is also 100 Hz. With the chip powered again, 100 Hz was back and 27 [dB](glossary.md#db) stronger, which is more than 20 times. The firmware was not the same in these two recordings, so it was a strong hint and not proof.

![Bars of three hum tones in dBFS, with the knob-reading chip powered and unpowered. 100 Hz: -44.1 and -71.3. 689 Hz: -40.0 and -44.7. 1378 Hz: -48.8 and -51.2. Volume at maximum in both, but the firmware was not the same.](../images/hum_lines_and_suspects.svg)

*The chip is an ADS7830. [dBFS](glossary.md#dbfs) is the level in the recording: 0 is the loudest it can hold, and every 20 lower is ten times smaller.*

For the last recording I changed only the firmware, to one that keeps the processor busy, and 100 Hz fell from −44.1 to −87.3 dBFS. New code can't make the mains quieter, so this tone came from the box, most likely from the knob reading.

## What worked

The pitch gave me two good suspects, the audio block and the knob reading. What they have in common, and the fix, is in [The hum that was my own code](01-hum-from-my-own-code.md).

## Check it on your bench

1. Connect the line or headphone output to a mixer or an audio interface. **Never connect [a speaker output](08-speaker-terminals-are-not-a-line-output.md), because it can damage the input.** Start with the input level low and your speakers turned down. Don't use a phone held to the speaker, it barely hears 100 Hz.
2. Record 10 seconds of the hum with nothing playing. Write down every knob position and how the device is powered.
3. Record 10 more seconds with the device off and the cable still in. Tones that stay do not come from the running device.
4. Look at the spectrum, a graph of how strong each frequency is. In Audacity, which is free, select the hum and open *Analyze -> Plot Spectrum*. Set *Size* to 65536 and *Axis* to *Log frequency*, which gives low tones more room. Point near a peak and read *Peak*, not *Cursor*, which only follows your mouse.
5. Write down the peaks and group them: which are multiples of the same number? A peak that fits no group can be the sum or the difference of two others, such as 789 = 689 + 100.
6. List what repeats in your device and do the sums:

   | What repeats | Its frequency |
   |---|---|
   | Audio block | sample rate / block size |
   | Knob reading | 1000 / time between readings in ms |
   | Display | redraws per second |
   | Mains, and its double | 50 and 100 Hz, or 60 and 120 Hz |

   To find the numbers, search your code for `sample_rate`, `dma_frame_num` or `dma_buf_len` (block size), and `delay(`, `vTaskDelay` or `millis()` (things done every few ms).
7. Look for a second match, even when the first one fits.
8. Change one suspect and record again. The tone that moves is the one you changed. If you double the block, look for the new tone at half the frequency, because the old one can stay as its second harmonic.

   ![Three lines of frequency, calculated. Today there are tones at 100 and 689 Hz. With the knobs read every 8 ms the tone from the knobs moves to 125 Hz. With blocks of 128 samples the tone of the block moves to 345 Hz, but a tone can stay at 689 Hz, which is twice 344.5. A mains tone stays at 100 Hz.](../images/move_the_suspect.svg)

If a peak has no name, or you can't change the code, go on to [Unplug it until it goes quiet](03-unplug-it-until-it-goes-quiet.md).

## Going deeper

**Before you try 8 ms**, check the tick, the smallest step a FreeRTOS delay can make. It is 1 ms in Arduino-ESP32, but 10 ms by default in plain ESP-IDF, where 8 ms is not possible until you raise `CONFIG_FREERTOS_HZ`.

**Block rates** (calculated):

| Block size | at 44.1 kHz | at 48 kHz |
|---|---|---|
| 32 | 1378 Hz | 1500 Hz |
| 64 | 689 Hz | 750 Hz |
| 128 | 345 Hz | 375 Hz |
| 256 | 172 Hz | 188 Hz |
| 512 | 86 Hz | 94 Hz |

Check the DMA buffer size too (DMA moves sound to the codec, the chip that turns numbers into sound and back, without the processor's help). In my firmware `DMA_FRAMES` equals `BLOCK_FRAMES`, so both give the same tone. If yours differ, calculate both.

**How fine the spectrum is.** The step between two points is the recording's sample rate divided by *Size*. At 48 kHz, 65536 gives 0.7 Hz. A size of 2048 gives 23 Hz, too coarse to tell 100 from 120 Hz. You need at least *Size* samples of sound, here about 1.4 seconds.

## Where this comes from

- DubVoxBox: [docs/analog/README.md](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/analog/README.md), section "Hum (2026-12-20)", and [tasks/D09-steady-cpu-load.md](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tasks/D09-steady-cpu-load.md)
- [73f7097](https://github.com/jakubthedeveloper/DubVoxBox/commit/73f7097): the first reading, 100 Hz blamed on the mains
- [19d40cc](https://github.com/jakubthedeveloper/DubVoxBox/commit/19d40cc): the recording with the knob chip unpowered
- [893ac7a](https://github.com/jakubthedeveloper/DubVoxBox/commit/893ac7a): silence with the processor in reset
- [1a66505](https://github.com/jakubthedeveloper/DubVoxBox/commit/1a66505) and [e74a1f1](https://github.com/jakubthedeveloper/DubVoxBox/commit/e74a1f1): 100 Hz moved from the mains to the control scan
- [9742c9b](https://github.com/jakubthedeveloper/DubVoxBox/commit/9742c9b): the busy firmware, and 100 Hz down to −87.3 dBFS

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If you know what hums in your box now, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/02-what-is-that-hum.md>
