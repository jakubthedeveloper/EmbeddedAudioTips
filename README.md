# Embedded Audio Tips

Read these pages as a website: <https://jakubthedeveloper.github.io/EmbeddedAudioTips/>

My name is Jakub, and I'm interested in music, programming and electronics. I make music both in my solo project and with bands, and I play concerts, so I test the devices I build in real musical conditions.

This site collects the problems I ran into while working on those devices, instruments and effects on the ESP32 and other microcontrollers, and their solutions: what I heard, what I tried, what turned out to be wrong, and what finally worked.

The project sits where three things meet: **code**, **electronics** and **music**. A hum can come from a `while` loop. A drum hit can be lost in a resistor. A good delay time is chosen by ear.

You don't need to know all three. Every page starts with what you hear or see, explains the idea in plain words, and leaves the details for the end. Words that come back on many pages are in the [glossary](tips/glossary.md).

## Contents

### Clean sound

- 01 [The hum that was my own code](tips/01-hum-from-my-own-code.md): a steady tone in the quiet parts came from the processor falling asleep between blocks of audio.
- 02 [What is that hum? Read its pitch](tips/02-what-is-that-hum.md): how to get from the frequency of a noise to the part that makes it.
- 03 [Unplug it until it goes quiet](tips/03-unplug-it-until-it-goes-quiet.md): how to find the source by removing one thing at a time, and how a test can mislead you.
- 04 [Clicks at the edges of a sound](tips/04-clicks-at-the-edges.md): why sounds click when they start, stop or restart.
- 05 [My box makes a noise when I switch it on](tips/05-noise-at-switch-on.md): the order in which to wake up the codec, the audio stream and the amplifier.
- 06 [A ground loop between my sampler and the mixer](tips/06-ground-loop-with-the-mixer.md): why two devices that share ground twice make noise, and how an isolator in the power path opens the loop.
- 07 [One ground point, but not the metal box](tips/07-one-ground-point-not-the-box.md): where the ground wires meet in a low-voltage box, and how the screen's noise got into the sound.
- 08 [Can I connect the speaker terminals to a mixer?](tips/08-speaker-terminals-are-not-a-line-output.md): why neither contact is ground, and how to use the headphone socket instead.
- 09 [Where did my volume go?](tips/09-where-did-my-volume-go.md): one test tone recorded in two places shows where the level is lost.
- 47 [The chip setting that added noise](tips/47-chip-setting-that-added-noise.md): one setting that looked harmless on paper made my sampler noisy, and how to test a setting alone.

### Where analog meets digital

- 10 [Keep the voice analog, make only the echo digital](tips/10-keep-the-voice-analog.md): what a late copy does to a voice, and why my program never sends one.
- 11 [The little board between a microphone and an ESP32](tips/11-board-between-microphone-and-esp32.md): gain, mixing and volume with one op-amp chip, and the steady voltage that all of it needs.
- 12 [Can a DI box used backwards be a microphone input?](tips/12-di-box-used-backwards.md): what a passive DI box does in the other direction, and what the input behind it must be like.
- 13 [How do I protect an input without spoiling the sound?](tips/13-protecting-an-input.md): two diodes are fine for a drum pad, but a voice needs two resistors.
- 14 [The microphone hiding on my line input](tips/14-microphone-on-my-line-input.md): how the leftover parts of a removed microphone took the high tones out of my echo.
- 15 [A clip light: comparator or code?](tips/15-clip-light-comparator-or-code.md): why the program drives the overload light, and what that light can't see.
- 16 [Should the volume knob be analog?](tips/16-analog-volume-knob.md): which noise a plain potentiometer turns down together with the music, and what it can't help with.

### Pads, knobs, pedals and screens

- 17 [How do I connect a drum pad to an audio board?](tips/17-connecting-a-drum-pad.md): what each part between a pad and a line input does, and how to test it with a battery first.
- 18 [A hit or just a spike?](tips/18-hit-or-spike.md): how the program refuses drums that nobody played, by asking if the signal lasts.
- 19 [From a hard hit to an expressive sound](tips/19-from-a-hard-hit-to-an-expressive-sound.md): how the strength of a hit becomes loudness and pitch, and why it's easy to measure it too early.
- 20 [Knobs that stand still](tips/20-knobs-that-stand-still.md): why a value trembles when nobody touches the knob, and how a filter and a dead zone hold it.
- 21 [How does my box know that no pedal is plugged in?](tips/21-expression-pedal.md): one resistor that reads an expression pedal and keeps the echo working without it.
- 22 [Can my knobs share I2C wires with the audio chip?](tips/22-knobs-on-their-own-bus.md): why one stuck wire can silence the box, and which pins to take for a panel.
- 23 [A screen that does not flicker](tips/23-screen-without-flicker.md): how the order of drawing keeps a wave on the screen without black gaps.
- 24 [Sixteen keys on two wires](tips/24-sixteen-keys-on-two-wires.md): how to read a keypad, why one press can look like several, and where ghost keys come from.
- 25 [How does a MIDI input work without a shared ground?](tips/25-midi-in-without-a-shared-ground.md): how notes cross on light, and how to test the input with a battery first.
- 26 [Is this pin of my ESP32 really free?](tips/26-pin-already-taken.md): where to look before you solder to a pin, and how to test it with a multimeter.
- 46 [Can a car engine set the tempo of a drum machine?](tips/46-drum-machine-and-car-engine.md): how to turn slow answers into a steady MIDI clock, with a made-up engine for your bench and a real one in a parked car.

### Code that makes sound

- 27 [A millisecond and a half to make the next sound](tips/27-audio-deadline.md): what an audio deadline is, and how compiler settings and fast memory helped my echo to meet it.
- 28 [Which memory for the echo, which for the reverb?](tips/28-memory-for-echo-and-reverb.md): why the echo can live in slow memory outside the ESP32 and the reverb stays inside.
- 29 [Can reading the knobs make gaps in the sound?](tips/29-two-cores.md): when to give the sound a processor core of its own, and how the knobs reach it without waiting.
- 30 [Stuttering when sounds overlap](tips/30-stuttering-when-sounds-overlap.md): why my sampler broke up with several sounds at once, and why it now hands over 128 samples in one call.
- 31 [Many sounds, one output](tips/31-many-sounds-one-output.md): why dividing by the number of sounds makes a drum loop quieter, and how a limiter that looks ahead keeps it steady.
- 32 [Turning a knob without a zipper noise](tips/32-knob-without-zipper-noise.md): why a turn can rasp, and how to make the value glide inside the sound.
- 33 [Changing delay time like a tape machine](tips/33-delay-time-like-a-tape-machine.md): how the repeats bend in pitch when you turn TIME, and why the old ones don't come back in tune.
- 34 [When silence costs more than sound](tips/34-when-silence-costs-more.md): how the end of a reverb slowed the program down on a computer, and why my echo rounds tiny numbers to zero.
- 35 [How late is my echo?](tips/35-how-late-is-my-echo.md): measuring the delay through the whole box, making it the same every time, and why I don't subtract it.
- 36 [Can a timer made for LEDs play in tune?](tips/36-oscillator-from-an-led-timer.md): why whole hertz put the low notes out of tune, and how the same timer gets within a cent.
- 37 [Long samples from a slow card](tips/37-long-samples-from-a-slow-card.md): why my sampler keeps the start of every long sound in memory and fetches the rest while it plays.
- 38 [The SD card that worked, but lied](tips/38-sd-card-that-lied.md): why a good start of the card proves little, and how to test a speed before you trust it.
- 39 [One stray letter silenced my echo](tips/39-one-stray-letter.md): how a single character on the serial port could mute the box, and why commands are now whole lines.
- 40 [The bug that hides when you plug in USB](tips/40-bug-that-hides-on-usb.md): showing the failed step on the box's own screen, and saving a preset so that a failure doesn't destroy the old one.

### Working with ESP32 and AI

- 41 [Letting AI hear the device](tips/41-letting-ai-hear-the-device.md): how a mixer and a script turn the sound of a box into numbers, and how to check that the numbers are true.
- 42 [Who turns the knob when AI writes the code?](tips/42-who-turns-the-knob.md): what AI can measure alone, what needs hands and ears, and how to do one test in turns.
- 43 [Listen before you flash](tips/43-listen-before-you-flash.md): how the same sound code runs on a computer and saves a file that you can hear, and what still has to wait for the board.
- 44 [Measured, calculated or guessed?](tips/44-measured-calculated-or-guessed.md): a file of facts with a source next to every number, for you and for your AI assistant.
- 45 [How much process does an AI team need?](tips/45-how-much-process-for-an-ai-team.md): what tests, reviewers and the real box each find, and how to choose between them.

## The devices behind these pages

| Device | What it is |
|---|---|
| [DubVoxBox](https://github.com/jakubthedeveloper/DubVoxBox) | Delay and reverb box for voice and melodica, with an analog dry path |
| [RudeBox](https://github.com/jakubthedeveloper/RudeBox) | Drum synthesizer played from a pad |
| [Samplotron](https://github.com/jakubthedeveloper/Samplotron) | Sampler with a keypad, MIDI and an SD card |
| [ESP32 Oscilloscope](https://github.com/jakubthedeveloper/ESP32-oscilloscope) | Sound on a small color screen |

## What AI did here

AI wrote most of the code for these devices. I changed some of it from time to time, kept checking it, and tested it on the real devices, not only with unit tests. I built the hardware, judged the sound by ear and made the decisions. So when a page says "my code", it means the code in my device, even though I did not type most of it.

AI also ran some of the measurements, [through a mixer connected to the device and the computer](tips/41-letting-ai-hear-the-device.md), and wrote the scripts that draw the diagrams.

The text of these pages was put together by AI too, so there may be mistakes. I try to catch them all, but if you find one that I missed, please [open an issue](https://github.com/jakubthedeveloper/EmbeddedAudioTips/issues).

## How sure is it?

These are notes from real builds, not laboratory reports. The pages say what was **measured**, **heard** or **calculated**. Your board, power supply and cables may behave differently, so every page also says how to check it on your own bench.

## Diagrams

All diagrams are drawn by the Python scripts in [diagrams/](https://github.com/jakubthedeveloper/EmbeddedAudioTips/tree/main/diagrams). They need Python 3 and nothing else:

```bash
python3 diagrams/build.py
```

## Questions or ideas?

If you have a question about one of these pages, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## License

The texts and diagrams are under [CC BY 4.0](https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/LICENSE): you can share and change them if you credit me and link to the original. The code shown on the pages and the Python scripts in `diagrams/` are under the [MIT license](https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/diagrams/LICENSE).

## Did it help?

If one of these pages helped you, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕
