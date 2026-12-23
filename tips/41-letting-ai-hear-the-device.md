# Letting AI hear the device

> **In short:** AI writes most of the code for my echo box, but it can't hear what comes out. So I connected the box to a mixer with USB, and now a script plays a test sound into the box, records the result and turns it into numbers that the AI can read. The numbers are only as good as the setup, so check the setup first, and keep the speakers off while it plays.

## The question

DubVoxBox is my echo and reverb box for voice and melodica, built on an ESP32 (a small processor). AI can check its own code with [tests and sound files on the computer](43-listen-before-you-flash.md). But a hum, a weak echo or a bent wave is made in the real box, by the real parts, and the code looks fine.

I could listen and describe it in words. "The echo is a bit dull" is true, but it doesn't say how much is missing or at which tones.

So AI wrote a small test program for the box and a script for the computer. It also starts the script and reads the report. I built the box, connected everything and tested it by ear.

## How it is connected

![The loop. The computer, where the AI runs the script, sends a test sound over USB to channel 3 of a mixer. The aux send of channel 3 passes it through a DI box used backwards to the input of the echo box. The line output of the echo box goes to channel 1 of the mixer, and from there over USB back to the computer as a recording. A second USB cable, the serial port, brings text from the box: how loud the sound is at its input. The aux send of channel 1 is all the way down and software monitoring is off, or the sound goes in circles. Speakers and headphones off, everything down before you connect, then up slowly. The test sound is at -20 dBFS and never above -6. Never use a speaker output. Phantom power off.](../images/hear_the_loop.svg)

The *[aux send](glossary.md#aux-send)* is an extra output of a mixer, with its own small knob on every channel. I use it to send only the test sound to the box. My box expects a microphone, so there is also [a DI box used backwards](12-di-box-used-backwards.md) in front of it. A box with a line input doesn't need one.

The second cable is worth having. Over the [serial port](glossary.md#serial-port) the box itself says how loud the sound is at the input of its [codec](glossary.md#codec), the chip that turns sound into numbers and back. If the sound reaches the box but not the recording, you know which half to look at.

## Before anything plays

A script plays whenever it's told to, also when you have your headphones on. These things come first:

- **Turn the speakers off and take the headphones off your ears.** Nobody has to hear the test. An echo box can also build up to full volume on its own when its repeats are turned up.
- **Turn the aux send of the returning channel all the way down.** Otherwise the box gets its own output back, goes round and round and can get very loud.
- **Switch off monitoring too**, in the recording program and on an audio interface (direct monitoring). It plays the input back to the output, and that is the same circle by another way.
- **Start with every level down and bring it up slowly.** A mixer can send much more than [the input of a codec can take](13-protecting-an-input.md).
- **Put a limit in the script.** Mine plays at −20 [dBFS](glossary.md#dbfs), where 0 is the loudest a file can hold, and refuses anything above −6. The limit is in the code, so it doesn't depend on what the AI remembers. It doesn't replace the aux knob, which comes after it.

## One measurement

For the test the box does something very simple: it plays the sound back once, a quarter of a second late. The direct voice in my box is analog and comes out at once, so one recording holds both. I call them the voice and the echo here, although the test sound is only a tone.

![Four rows, each with the sound that is played and the numbers that come back, from one run on my echo box. 1, is everything connected: a tone of 1 kHz at -20 dBFS, 2 seconds, is 28 dB above the quiet level at the codec and 79 dB above the noise in the recording; under 20 dB in either place the script stops. 2, how much noise: silence, 3 seconds each, gives -60.0 dBFS with the echo off and -57.6 with it on. 3, is the level right: a tone of 1 kHz at -20 dBFS arrives at the codec's input at -22.5 dBFS RMS with 0 samples cut off. 4, what happens to the sound: a slide from 20 Hz to 20 kHz in 6 seconds shows the echo 7.9 dB below the voice at 1 kHz, even within 0.4 dB from 50 Hz to 15 kHz, with its 2nd and 3rd harmonic at -58 and -62 dB. The levels in dBFS hold only for the knob positions of that day.](../images/hear_one_measurement.svg)

*Harmonics* are extra tones at two, three and more times the pitch. A clean tone has almost none, so they show how much the wave was bent on the way.

The AI doesn't listen to the recording. It reads a page of text with these numbers.

This is what the loop was used for in my box:

- The echo was 35 dB below the voice and had lost its high tones. After each repair the same measurement ran again, until the echo was even: [The microphone hiding on my line input](14-microphone-on-my-line-input.md).
- The echo comes 7.74 ms late: [How late is my echo?](35-how-late-is-my-echo.md)
- Several versions of the program were recorded with the same knobs, to compare their hum: [The hum that was my own code](01-hum-from-my-own-code.md).

## Can I trust the setup?

A loose cable gives numbers too. They are just the numbers of the noise. So the setup needs a test of its own, and a test that ran yesterday says nothing about today, because cables get unplugged and knobs get turned.

![Three checks. 1, without the box: a cable goes from the aux send straight to channel 1 of the mixer and a tone is played. You should get the same tone back, clean. If not, the fault is in the mixer, a cable or the computer, not in the box. 2, silence: the box is connected with its effects off and nothing is played. You should get a low, steady level, and nothing quieter than it can be measured. Hum here is there in every later recording too. 3, a known tone of 1 kHz at -20 dBFS through the box: it should be 1 kHz and at least 20 dB above the silence, both at the box and in the recording. Missing at the box means the way in, missing only in the recording means the way out. In all three, the aux send of channel 1 is all the way down, software monitoring, speakers and headphones are off, phantom power is off, and everything is turned down before a cable is moved.](../images/hear_three_checks.svg)

My script does the third check before every series and stops if it fails, and the silence is a part of every run. The first check is common practice and not a part of my script. It's worth doing on a new setup, because it's the only one that shows the mixer without the box.

## When the numbers were wrong

Once everything passed. The tone was far above the noise, the codec had cut off nothing, and the recording had room to spare. Only the harmonics in the report looked bad. This is how the recording looks from close up:

![Two measured waves of the same 1 kHz tone at the output of my echo box, recorded through the mixer. Before, with GAIN higher: the tops are cut off flat at about half of what the recording can hold, with the highest point at -5.2 dBFS. The codec counted 0 samples cut off. The 3rd harmonic of this wave is at -12 dB. After, with GAIN lower and the mixer set differently: the wave is round, although it is higher, with the highest point at -1.9 dBFS. The codec counted 0 again, and the 3rd harmonic is at -71 dB. The codec got a round wave. It was cut off later, on the analog way out, where no counter looks.](../images/hear_flat_tops.svg)

The first explanation was the amplifier behind GAIN. It stands in front of the codec and of the direct path, so it would bend the voice and the echo alike. But the codec got a round wave. By its own meter the highest point was 3.1 dB above the average (RMS), as in a clean tone, and in the flat wave it's only 1.3 dB. The echo, once the tone had stopped, didn't have the strong 3rd harmonic either.

So the wave was cut off later, in the direct path, at the output of the box or at the input of the mixer. The recordings can't tell which. It was round again after GAIN was turned down and the mixer was set differently. The counter sits at the codec's input and can't see what happens after it.

In the same series the report was wrong in a second way. My script looks for an echo down to 40 dB below the voice, and in some runs the echo was just under that. The script then took the voice for the echo and reported a loud and even one. It also asked if the switch for the direct voice was off, which was a hint that something didn't fit.

An AI that reads only the report can believe both. So the recordings stay on the disk next to the report, and a strange number is a reason to look at the wave before anyone repairs the box.

## What a recording can say, and what it can't

**It's good at comparing.** The voice and the echo go through the same cables and the same mixer, so the mixer's knobs drop out when you compare them. Here only the level of the returning sound was turned down between two runs (measured):

| | Before | After |
|---|---|---|
| Highest point of the recording | −1.4 dBFS | −12.2 dBFS |
| Noise, echo off | −71.4 dBFS | −80.9 dBFS |
| Echo against the voice, 1 kHz | −35.1 dB | −35.1 dB |

The first two numbers describe the knobs as much as the box, and only the last one describes the box alone. If your box has no direct voice, compare two versions of your program with the same knobs.

**It can't hear below its own noise.** In my setup the noise at the codec's input was about 20 dB above the limit in the codec's datasheet. So this setup can't show if 24-bit sound would be better than my 16-bit.

**It doesn't point at the part.** It said that the echo was weak and dull. To find the capacitor that did it, I had to go along the path with a probe and a soldering iron.

**It doesn't say what sounds good.** Two cures for my hum were only 1.4 dB apart in total noise. I chose between them by ear, from the recordings. How AI and I share this work is in [Who turns the knob when AI writes the code?](42-who-turns-the-knob.md)

## Check it on your bench

You need a mixer or an audio interface that can record one channel alone. Some small mixers send only the whole mix to the computer, and then the test sound gets into the recording without passing the box. With an audio interface you don't need an aux send: its line output goes to the box, and the box to its line input. Where the steps say aux send, use the output level of the interface.

The small program in [Going deeper](#going-deeper) makes a test tone and reads a recording. You can run all of this by hand first, with any program that plays and records. To do it alone, the assistant must be able to run commands on your computer. With a chat window, run the program yourself and paste its result.

1. Turn off the speakers, take the headphones off your ears, and turn down every channel and every aux send. Switch off monitoring in the recording program and on the interface. Switch off [phantom power](glossary.md#phantom-power), 48 volts for microphones.
2. **Without the box.** Connect the aux output to the line input of channel 1 with one cable. Leave the aux send of channel 1 all the way down. Play `tone.wav` to the mixer and record channel 1 at the same time. Bring up the aux send of the playing channel and then the level of channel 1, a little at a time, and play the file again after each step. Read the recording with the program. If it reports a problem here, it isn't your box.
3. Turn everything down again and switch the box off. Connect the aux to its input and its **line or headphone output, [never a speaker output](08-speaker-terminals-are-not-a-line-output.md)**, to channel 1. If the box has its own power supply, check first that USB may be connected at the same time. Switch the box on, and only then bring up channel 1, because a box can thump at power-on.
4. **Silence.** Turn the effects off and record a few seconds with nothing playing. Read only the first line, silence. The warning about the tone is normal here. Then turn channel 1 down, switch the box off, bring the channel back to the same place and record again. What is still there doesn't come from the running box. If the box hums only when its USB cable is in, the cable may be closing [a ground loop](06-ground-loop-with-the-mixer.md).
5. **The tone.** Turn channel 1 and the aux down, switch the box on and bring channel 1 back. The box has to pass the sound through, with its effects still off. Play the tone and bring up the aux from zero until the program shows at least 20 dB above the silence. Then open the recording in an audio editor and zoom in until you see single waves. The tops should be round. Only look at it. If you want to hear it, turn the volume down first.
6. Take a photo of the knobs. Now the AI can take over, and you have your own numbers to compare with its first report.

Give your assistant rules for measuring too. The check before every series and the limit of −6 dBFS come from my project:

```text
Before you play a sound, restart the box or load a program, ask me to
turn the speakers down and take the headphones off. Wait for my answer.
Send sound only to the mixer, by its name, never to the default device.
Start at -20 dBFS and ask before you make it louder. Never play above
-6 dBFS.
Before every series, check that the mixer and the box are connected and
that a short tone gets through. If it doesn't, stop and tell me where it
gets lost. Don't work around it.
Keep every recording next to its report.
If a number looks strange, look at the wave before you explain it.
```

The default device is often the speakers of the computer, so don't leave out the rule about it.

## Going deeper

**The program.** Save it as `tone_check.py`. It needs Python 3 and NumPy. On Debian or Ubuntu install it with `sudo apt install python3-numpy`, on Windows with `py -m pip install numpy`, and there write `py` instead of `python3`. It doesn't play or record anything, it only makes the file and reads the recording. It was tested on made-up faults and on saved recordings from my box, and it found the flat wave from the picture.

```python
import sys
import wave
import numpy as np

RATE = 48000
TONE_HZ = 1000
LEVEL_DBFS = -20          # never above -6
if LEVEL_DBFS > -6:
    sys.exit("too loud: keep LEVEL_DBFS at -6 or lower")

def db(value):
    return 20 * np.log10(max(value, 1e-9))

def make(path):
    t = np.arange(3 * RATE) / RATE
    tone = 10 ** (LEVEL_DBFS / 20) * np.sin(2 * np.pi * TONE_HZ * t)
    fade = np.linspace(0, 1, RATE // 20)          # no click at the edges
    tone[:len(fade)] *= fade
    tone[-len(fade):] *= fade[::-1]
    quiet = np.zeros(2 * RATE)
    sound = np.concatenate([quiet, tone, quiet])
    with wave.open(path, "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(RATE)
        f.writeframes((sound * 32767).astype("<i2").tobytes())

def read(path, channel=1):
    try:
        with wave.open(path, "rb") as f:
            rate, width, channels = f.getframerate(), f.getsampwidth(), f.getnchannels()
            data = f.readframes(f.getnframes())
    except wave.Error:                            # for example 32-bit float
        width = 0
    if width not in (2, 4):
        sys.exit("save the recording as a 16-bit WAV")
    sound = np.frombuffer(data, f"<i{width}").reshape(-1, channels)[:, channel - 1] / 2 ** (8 * width - 1)

    # Loudness of every quarter of a second. The tone is where it gets loud.
    step = rate // 4
    loud = [np.sqrt(np.mean(sound[i:i + step] ** 2)) for i in range(0, len(sound) - step + 1, step)]
    if max(loud) == 0:
        sys.exit("only zeros: is this the right channel?")
    start = (next(i for i, level in enumerate(loud) if level >= 0.7 * max(loud)) + 1) * step
    tone = sound[start:start + rate]
    if len(tone) < rate:
        sys.exit("no whole second of tone: is the recording cut short?")

    spectrum = np.abs(np.fft.rfft(tone * np.hanning(rate)))      # one step = 1 Hz
    pitch = 20 + int(np.argmax(spectrum[20:]))
    peak = [spectrum[pitch * k - 3:pitch * k + 4].max() for k in range(1, 6) if pitch * k + 4 < rate / 2]
    above = db(max(loud)) - db(min(loud))
    harmonics = [db(p / peak[0]) for p in peak[1:]]

    print(f"silence        {db(min(loud)):6.1f} dBFS")
    print(f"tone           {db(max(loud)):6.1f} dBFS, {above:.0f} dB above the silence")
    print(f"highest point  {db(np.abs(sound).max()):6.1f} dBFS")
    print(f"pitch          {pitch} Hz")
    print("harmonics 2-5 ", ", ".join(f"{h:.0f}" for h in harmonics), "dB")
    if abs(pitch - TONE_HZ) > 5:
        print("-> this is not the test tone: check the cables and the sample rate")
    elif above < 20:
        print("-> the tone is too quiet: bring the level up a little")
    elif np.abs(sound).max() > 0.89:
        print("-> too close to the ceiling: turn the recording channel down")
    elif max(harmonics) > -40:
        print("-> the wave is bent: something on the way is too loud")

if len(sys.argv) == 3 and sys.argv[1] == "make":
    make(sys.argv[2])
elif len(sys.argv) in (3, 4) and sys.argv[1] == "read":
    read(sys.argv[2], *map(int, sys.argv[3:]))
else:
    sys.exit("tone_check.py make tone.wav   or   tone_check.py read recording.wav [channel]")
```

`python3 tone_check.py make tone.wav` makes the tone, with two seconds of silence before and after it. Record a bit longer than the file. `python3 tone_check.py read recording.wav 2` reads channel 2 of a WAV file, or channel 1 without the number. Save the recording as a 16-bit WAV.

The result for the flat wave:

```text
silence         -58.4 dBFS
tone             -6.6 dBFS, 52 dB above the silence
highest point    -5.2 dBFS
pitch          1000 Hz
harmonics 2-5  -42, -12, -38, -22 dB
-> the wave is bent: something on the way is too loud
```

The 3rd harmonic is the second of the four numbers, −12 dB. For the round wave this program gives −71. The limit of −40 dB is only a starting value for a clean box. An effect that distorts on purpose will always be over it.

If the pitch comes out as 919 or 1088 Hz, one side works at 44,100 numbers a second and the other at 48,000.

**How the echo is separated.** The slide from 20 Hz to 20 kHz touches every tone once. The script knows exactly what was played, so it can calculate what a single click would have looked like at the output. There the voice and the echo are two separate clicks, and each one can be measured alone.

## Where this comes from

All in the public [DubVoxBox](https://github.com/jakubthedeveloper/DubVoxBox) repository:

- [Testing on the hardware](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/hardware-testing.md): the setup, the levels and the check before every series
- [`tools/codec_check.py`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tools/codec_check.py), the script, and [`tools/codec_check/main.cpp`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tools/codec_check/main.cpp), the test program in the box
- [Analog notes, section "Codec path check"](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/analog/README.md#codec-path-check-2026-12-18), with the results
- [Device notes](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/device/stage-2.md), section D4, with this series. It still names the amplifier behind GAIN as the cause of the flat wave.
- [DEVICE_PLAN.md](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/DEVICE_PLAN.md), section 5: what this setup can measure
- [The task about the hum](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tasks/D09-steady-cpu-load.md), with the recordings that were compared
- Commits: [the script and the test program](https://github.com/jakubthedeveloper/DubVoxBox/commit/fd89f21), [the check of the whole path](https://github.com/jakubthedeveloper/DubVoxBox/commit/55a48f8)

The waves, the numbers in the table and the echo that the script missed are from saved recordings and reports that are not in the repository.

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If your AI can measure your box now, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/41-letting-ai-hear-the-device.md>
