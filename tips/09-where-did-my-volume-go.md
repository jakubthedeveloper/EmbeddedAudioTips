# Where did my volume go?

> **In short:** My sampler was much too quiet at the mixer, even with its volume at maximum. I recorded the same test tone at its output jack and straight from the headphone socket of the audio board inside, and the socket was about 23 [dB](glossary.md#db) louder. So the level was probably lost in the parts between them, and I repaired those instead of turning up the [gain](glossary.md#gain) in the code.

## What I heard

Samplotron is my sampler, built on a ready-made audio board with an ESP32 (a small processor). I played a drum loop at full volume with the mixer's channel gain at +40 dB, and it was still quiet.

The loop itself was not the reason, because its loudest hit almost reaches the top of what a file can hold.

## What was going on

On the way to the mixer the sound passes the program, the *codec* (the chip that turns numbers into voltage), a headphone socket, a small transformer, the volume knob and the output jack. Each of them can lose level, and at the end of the chain it all sounds the same: too quiet.

So one recording says that something is wrong, but not where. For that you need a second one, taken earlier in the chain.

![The path of the sound: program, codec, headphone socket, transformer, volume knob, output jack. Recording 1 is taken at the output jack. Recording 2 is taken at the headphone socket, so it skips the transformer, the knob and the jack. Both go to a mixer and a computer.](../images/two_places_to_record.svg)

## What I tried

The code really did turn the sound down, so I repaired that first. My old mixing code played every sound at about 0.22 of its level, even a single one, to leave room for others. I replaced it, and now a single sound at full volume goes out exactly as loud as it is in the file. I also took away a small boost in the codec that was no longer needed. Together that made a single sound 8.7 dB louder (calculated).

The output was still too quiet. In a recording from the mixer the loudest hit of the loop reached only −28.4 [dBFS](glossary.md#dbfs) (decibels below the loudest level a recording can hold, so −28 is quieter than −13).

Next I checked the codec. The program reads its volume settings back at every start, and they were at 0 dB, so those settings were not the reason.

Then I had to find the place. The level of music changes all the time, so I used a steady test tone instead. I recorded it at the output jack, and then with the mixer connected straight to the headphone socket.

![Two waves of the same 1 kHz tone on one scale. At the output jack it is almost a flat line, with a peak of -36.6 dBFS. At the headphone socket it is 14 times taller, with a peak of -13.5 dBFS, which is 23.1 dB more. The peaks are measured. The mixer's gain was not written down for recording 2, so the difference is a strong hint, not an exact loss.](../images/same_tone_two_places.svg)

This comparison is only fair if the volume and the mixer's gain were the same both times. I didn't write down the gain for the second recording, so I treat the 23 dB as a strong hint and not as an exact loss.

## What worked

The hint was enough to know where to work: after the headphone socket. The recordings don't show if it was the transformer, the knob, the jack or a wire. I repaired the whole output, and now the path is short:

headphone socket -> volume knob -> output jack

The knob is wired as a [voltage divider](glossary.md#voltage-divider). One outer leg gets the signal, the other outer leg goes to ground, and the middle leg feeds the jack. The page about [speaker terminals](08-speaker-terminals-are-not-a-line-output.md) has a drawing of it.

The level was fine after that, with no extra gain in the code. How the grounds are connected is a separate story, in [One ground point, but not the metal box](07-one-ground-point-not-the-box.md).

## Why this way

Adding 23 dB in the code looks easier than opening the box, but digital sound has a ceiling. The loudest hit of my drum loop is already close to it, so there is almost nothing to add. My mixing code has a [*limiter*](31-many-sounds-one-output.md), which turns the sound down when it would go over the ceiling, and it would then work on every loud hit.

![Bars of three example drum hits. In the file the hard hit is at -1 dBFS, the softer hit at -12 and the ghost note at -24. With 23 dB added in the code they are at 0, 0 and -1, because nothing can go above 0 dBFS. Calculated.](../images/gain_meets_the_ceiling.svg)

The groove would lose its accents, and the hard hit would still be quiet at the mixer, because the fault after the headphone socket would still be there.

Removing the 0.22 was different. There the code itself was the place where the level was lost, so the code was the right place to repair it.

## Check it on your bench

**Take the headphones off and turn the speakers down first**, and again each time you move the cable. A steady tone is unpleasant when it is loud.

You need a cable with a stereo plug for the headphone socket, with only the tip and the sleeve going to the mixer. A mono plug doesn't belong there, because it joins the right channel to ground.

1. Put a test tone on your device as an ordinary sample. Mine was 1 kHz with its [peak](glossary.md#peak-and-rms) at −12 dBFS, 4 seconds long. Play it alone, with the volume in the program and the volume knob on the device both at maximum. Otherwise a healthy device looks faulty.
2. Start at the headphone socket, which should be the louder place. Bring the mixer's gain up slowly from the bottom, stay well below the top, and record. Write down the gain, the mixer input and both volumes.
3. Move to the output jack with its usual cable and record again. Use the same mixer input and don't touch the gain or the volumes.
4. Compare the two levels.

![Two results. If the socket is clearly louder than the jack, the level is lost between the two: check the transformer if there is one, the knob, the jack, the wires and the solder joints. If both are about the same, it is not lost between them: check the sample, the volume in the code, the chip settings, the cable and the mixer.](../images/where_the_level_is_lost.svg)

Use the headphone socket for this and [never the speaker terminals](08-speaker-terminals-are-not-a-line-output.md).

## Going deeper

### Make the tone and read its level

Both commands use the free program `ffmpeg`. The first one makes the tone, with a 10 ms fade at each end so that it doesn't click:

```bash
ffmpeg -f lavfi -i "sine=frequency=1000:sample_rate=44100:duration=4" \
  -af "volume=6dB,afade=t=in:d=0.01,afade=t=out:st=3.99:d=0.01" \
  -ac 1 -c:a pcm_s16le tone.wav
```

`ffmpeg` makes its sine at −18 dBFS, so 6 dB more gives −12. The second command reads two seconds from the middle of a recording. Set `-ss` to a moment when the tone is already playing:

```bash
ffmpeg -ss 3 -t 2 -i recording.wav -af volumedetect -f null -
```

Compare `mean_volume` of one recording with `mean_volume` of the other.

### The numbers

| 1 kHz tone | Output jack | Headphone socket | Difference |
|---|---|---|---|
| Peak | −36.58 dBFS | −13.47 dBFS | 23.11 dB |
| Average level (RMS) | −39.59 dBFS | −16.48 dBFS | 23.11 dB |

23.11 dB is 10^(23.11 / 20), so about 14.3 times.

**A recording against the file.** If the recording is much quieter than the file, as with my drum loop, something is probably wrong. But the difference is not the number of dB that were lost, because the mixer's gain and its converter are in it too. To measure a loss, compare two recordings made through the same mixer with the same settings.

**What the chip check can tell.** Reading a setting back shows that the chip received it, not what voltage comes out. But the codec, an ES8388, can add at most 4.5 dB at its output, so no setting there could make up for 23 dB.

## Where this comes from

All in the public [Samplotron](https://github.com/jakubthedeveloper/Samplotron) repository:

- The measurements, in the last version that still had them: [the drum loop](https://github.com/jakubthedeveloper/Samplotron/blob/f721190affced1cea1854dd520423ec512dcad86/docs/measurements/sample-test-2026-09-09.md), [the tone at the output jack](https://github.com/jakubthedeveloper/Samplotron/blob/f721190affced1cea1854dd520423ec512dcad86/docs/measurements/calib-2026-09-10.md), [the tone at the headphone socket](https://github.com/jakubthedeveloper/Samplotron/blob/f721190affced1cea1854dd520423ec512dcad86/docs/measurements/kalib2-2026-09-10.md)
- [documentation.md](https://github.com/jakubthedeveloper/Samplotron/blob/main/docs/documentation.md#audio-output-grounding-and-power), with the output wiring as it is now and the mixing levels
- Commits: [the new mixing code](https://github.com/jakubthedeveloper/Samplotron/commit/0ee2330), [the repaired output](https://github.com/jakubthedeveloper/Samplotron/commit/7abccdf) (it and the measurement notes still tell you to join the ground to the metal box, which I later [undid](07-one-ground-point-not-the-box.md))

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If you found where your volume went, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/09-where-did-my-volume-go.md>
