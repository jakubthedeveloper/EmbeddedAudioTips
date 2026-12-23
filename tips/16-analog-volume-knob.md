# Should the volume knob be analog?

> **In short:** In my boxes the last volume knob is analog and the program doesn't know about it. It comes after the chip that turns numbers into sound, so it turns down the noise of that chip together with the music, while a volume in the code turns down only the music. It can't help with noise that is added after it, or with distortion that happened before it.

## The question

A volume can be one line of code: multiply every [sample](glossary.md#sample) by a number between 0 and 1. It costs almost nothing, and the program can save it and change it by itself. So why add a *potentiometer* (a knob that passes on a part of the voltage) and wires for it?

My three boxes all have both kinds:

| Box | Volumes in the program | The last knob, analog |
|---|---|---|
| DubVoxBox, echo and reverb for voice | how much voice goes into the echo, how loud the echo is, how loud the reverb is | VOLUME, after the voice and the effects are added |
| RudeBox, drum synthesizer | how loud each hit is, from the strength of the strike | VOLUME, after the [codec](glossary.md#codec) |
| Samplotron, sampler | the volume of each sample | VOLUME, between the headphone socket and the output jack |

The *codec* is the chip that turns sound into numbers and back. The program sets the balance between the sounds, and the potentiometer sets how loud everything is together.

## What happens to the noise

The codec adds a little noise of its own, about the same whether the music is loud or quiet. So it matters on which side of the codec you turn down.

![Three rows, each with a chain: program, codec that adds its noise, knob. The levels are an example, calculated in dB. At full volume the music is at 0 and the noise at -60, so they are 60 dB apart. That is a lot of noise: a codec alone can be much quieter, and the ES8388 is typically at -96 dB. Turned down by 20 dB in the code, the music is at -20 and the noise still at -60, only 40 dB apart. Turned down by 20 dB with the knob, the music is at -20 and the noise at -80, still 60 dB apart. Noise that is added after the knob is left out.](../images/volume_in_code_or_knob.svg)

The knob doesn't clean the sound, because the distance between the music and the noise stays as it was. But a volume in the code makes that distance smaller. You notice it when you play quietly, because the noise in the pauses is as loud as ever.

I saw this in DubVoxBox when it still had [a hum that came from my own code](01-hum-from-my-own-code.md). With the echo and the reverb at zero the program was sending pure silence, and the hum was still there, because it came in at the output of the codec. No volume in the code could have turned it down. The VOLUME knob could: in a recording made while I turned it, the two main tones of the hum rose and fell together by about 40 [dB](glossary.md#db).

That was not a cure, because with the knob up the hum was back too. I still had to repair the cause.

## What the knob doesn't cover

![The end of the chain in DubVoxBox: the voice after GAIN and the echo and reverb from the codec go to SUM, then come the VOLUME knob, the OUTPUT op-amp, a cable with a DI box, and the mixer with the speakers. Before the knob, the noise of the codec, GAIN and SUM and hum that comes in with the echo and reverb go down with the music. Tops that were cut off there get quieter, but stay distorted. The knob doesn't touch the noise of the output op-amp, a thump at switch-on if there is one, hum picked up by the cable, and the noise of the mixer and the speaker amplifier. Turn the mixer down before you switch the box on. Not a schematic.](../images/what_the_volume_knob_covers.svg)

### Noise that is added later

If the box is turned low and the mixer is turned up to make up for it, the mixer also turns up everything that joined after the knob. So keep the box fairly loud: first turn down the gain of the mixer, then turn the box up until the level is right again.

In DubVoxBox there is an op-amp (a small amplifier) between the knob and the output jack. It may thump when the box is switched on, and VOLUME at zero doesn't stop that. A mute in the codec doesn't either, as [the page about noise at switch-on](05-noise-at-switch-on.md) shows. **Turn the mixer down before you switch the box on**, whatever the knob on the box shows.

### A speaker amplifier in the box

Such an amplifier has its own hiss, and a knob in front of it doesn't change that hiss.

Check also where the amplifier takes its sound from. On my audio board, an ESP32 Audio Kit, the speaker amplifiers are connected straight to the codec. A knob wired to the headphone socket doesn't turn the speakers down at all, so for them a volume in the program is the simple way.

**Never put a volume potentiometer on the speaker terminals.** It isn't made for that much power, and on this board [neither terminal is ground](08-speaker-terminals-are-not-a-line-output.md), so grounding one end of the potentiometer can damage the amplifier.

### Distortion from before the knob

Every stage has a ceiling, and a wave that is too tall gets its tops cut off. A knob after that makes the damaged wave smaller. Here a volume in the code has the advantage, because it works before the ceiling of the codec.

![Three charts of the same 250 Hz tone, calculated. The mix is 6 dB too loud for the codec, so its tops are cut off flat at the ceiling. Turned down by 10 dB with a knob after the codec, the wave is smaller, but the tops are still flat. Turned down by 10 dB in the code, before the codec, it is smaller and whole. The program needs room above the ceiling for this, for example float numbers.](../images/quieter_but_still_flat.svg)

So with an analog volume you still have to set the level inside the box, and a [clip light](15-clip-light-comparator-or-code.md) helps with that. If it distorts at every position of VOLUME, turn down something before it.

## Why this way

In DubVoxBox a volume in the code could not do the job. [The voice stays analog](10-keep-the-voice-analog.md) and never comes back out of the program, so the program could turn down only the echo and the reverb. The knob stands after the point where they meet, so it turns down both.

In RudeBox the program makes the whole sound, so a volume in the code would work there too. If you have that choice, these are the points for an analog knob:

- The noise of the codec goes down with the music.
- It needs no input of a converter. DubVoxBox and RudeBox read their knobs through a converter with eight inputs, and all eight are taken.
- It needs no code against [values that tremble](20-knobs-that-stand-still.md) or steps that you can hear.
- It works even if the program hangs. In an echo box it also turns down an echo that starts to howl.

And these are the points against it:

- The program doesn't know where the knob is. It can't save the volume, show it, fade it or change it over [MIDI](glossary.md#midi). In Samplotron the volume of each sample is saved with the settings, and the position of the last knob isn't.
- How the volume grows along the turn is decided when you buy the potentiometer. In code it's one number that you can change.
- A worn potentiometer crackles.
- What comes after the knob can load it. In DubVoxBox an op-amp stands between the knob and the cable, and [the page about the board](11-board-between-microphone-and-esp32.md#4-output-volume-and-the-cable) shows this circuit.

If your box always plays into a mixer, the fader of the mixer does the same job, because it also comes after the codec. And if the volume has to be saved or changed by the program, keep it in the code and add a knob after the codec only if you hear the noise.

## Check it on your bench

This tells you if an analog knob would help a box that has its volume in the code. Start with the mixer down.

![A test in two steps, with the mixer at the same setting. Step 1: box on, volume in the code at zero, mixer as loud as you need. If it is quiet, there is no noise to turn down and the volume in the code is good enough. If there is noise, go to step 2: box off, cable in. If the noise is gone, it needs the box to be on, and a knob can help if it isn't a ground loop. If it stays, it comes from after the box and a knob in the box can't help, so turn the mixer down first, then the box up. Some codecs mute on pure silence, so noise that returns with every quiet note counts as noise. Turn the mixer down before you switch the box on or off.](../images/would_a_knob_help.svg)

1. Switch the box on, play something at the quietest volume that you really use, and bring the mixer up until it's as loud as you need. Remember the setting of the mixer.
2. Stop the music, set the volume in the code to zero and listen. Some codecs mute themselves when they get pure silence. If you hear the noise come back with every quiet note, count it as noise.
3. If there is noise, turn the mixer down, switch the box off and leave the cable in. Then bring the mixer back to the same setting and listen again. If the noise is gone, it can still be a ground loop that only sounds with the box on, and a knob doesn't cure that, so do [the test for a ground loop](06-ground-loop-with-the-mixer.md#is-it-a-ground-loop) before you add one. If the noise stays, a louder box and a lower mixer can help, but not against the hiss of a speaker amplifier after the mixer.
4. **Turn the mixer down before you switch the box on again, and also before you play music or raise the volume in the code.** A quiet test can leave the mixer high.

If your box already has an analog knob, stop the music, turn the microphone down if there is one, and turn the knob slowly from zero to full. Start with the mixer low and raise it only until you hear something. Noise that grows with the knob comes in before it. Noise that stays the same comes in after it. [Unplug it until it goes quiet](03-unplug-it-until-it-goes-quiet.md) shows how to go on from there. **Turn the knob and the mixer down before you play again**, because the knob is now at full.

## Going deeper

**Where to connect the knob.** One outer lug gets the signal, the other goes to ground, and the middle one is the output. The page about [speaker terminals](08-speaker-terminals-are-not-a-line-output.md#what-worked) has a drawing. No steady voltage should stand on the potentiometer, or it can scratch when you turn it. In DubVoxBox a capacitor on each side of the knob takes care of that.

**The curve.** With an ordinary (linear) potentiometer, half a turn gives half the voltage, which is only −6 dB, and most of the change is squeezed into the start of the knob. A potentiometer with an *audio* (logarithmic) taper spreads it more evenly. In the code of DubVoxBox the LEVEL knob, which sets how loud the echo is, is curved too, and half a turn gives −12 dB. The formula comes down to this:

```cpp
float gain = level * level;   // level is the knob, 0 to 1
```

**Fewer bits.** RudeBox sends 16-bit numbers to the codec. Every 6 dB down in the code leaves one bit less for the music, so at −40 dB a bit more than 9 of the 16 are left. In practice this is not the main problem. The rounding of 16-bit numbers makes noise about 98 dB below the loudest tone (calculated), and the codec's own noise is typically 96 dB below it (ES8388 datasheet). Hum from the box itself can be much louder than both.

**The third way: the volume inside the codec.** The ES8388 has two kinds of volume that the program can set:

| Registers | Where | Range |
|---|---|---|
| 26 and 27 (`0x1A`, `0x1B`) | on the numbers, before they become sound | 0 to −96 dB in steps of 0.5 dB |
| 46 to 49 (`0x2E` to `0x31`) | at the analog outputs | +4.5 to −45 dB in steps of 1.5 dB |

The first is a volume in the code by another name. The second works at the analog outputs, and the program can still save it. But its steps are coarser, and noise that gets in behind it stays. In DubVoxBox and RudeBox the outputs in use are set to 0 dB, and the knob does the rest.

## Where this comes from

- DubVoxBox: [SPEC.md](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/SPEC.md), sections 4, 5, 7 and 8, for the place of the knob and the eight inputs, and the [analog notes](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/analog/README.md#hum-2026-12-20) for the circuit and the recording of the hum
- DubVoxBox: [`panel_voicing.cpp`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/lib/fx_core/src/panel/panel_voicing.cpp), the curve of LEVEL
- RudeBox: [README](https://github.com/jakubthedeveloper/RudeBox/blob/main/README.md#controls), the knobs, and [`es8388.cpp`](https://github.com/jakubthedeveloper/RudeBox/blob/main/src/es8388.cpp), the codec settings
- Samplotron: [audio output](https://github.com/jakubthedeveloper/Samplotron/blob/main/docs/documentation.md#audio-output-grounding-and-power)
- The [ES8388 data sheet](https://www.armdesigner.com/download/ES8388_datasheet.pdf), for its noise and its volume registers

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If this page helped you choose your volume knob, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/16-analog-volume-knob.md>
