# Who turns the knob when AI writes the code?

> **In short:** AI wrote most of the code for my echo box and ran many of the measurements, but it can't solder, turn a knob or say if the echo sounds good. So the work goes best in turns: AI asks for one thing, you do it and say what you did and heard, and AI measures. Say exactly what you did, because one mixed-up jack was enough to point the search for a hum at the mixer, when the fault was inside the box.

## The question

DubVoxBox is my delay and reverb box for voice and melodica. I built it, I decide how it should sound and I test it by playing. AI wrote most of the program. It could also load a new version into the box, play a test tone through a mixer, record what came out, and read the messages that the box sends over its [serial port](glossary.md#serial-port). How to connect a box for that is in [Letting AI hear the device](41-letting-ai-hear-the-device.md).

That is a lot, and it's tempting to let it do everything. But a test of a real box always reaches a point where somebody has to move a wire or listen. Who does what then, and how do we not confuse each other?

## Who does what

The border is quite simple. AI gets what comes through the USB cable, and I get what needs hands, ears or a decision about the sound.

![Two lists with the box between them. AI, at the computer: write the program, load it into the box, play a test tone and record, read levels, times and errors, keep the notes. Me, at the bench: solder and move wires, turn knobs and press the pedal, listen and play music, say what I did and heard, decide how it should sound. AI sends to the box and reads from it over USB, directly and through a mixer. I work on the box with my hands and hear it with my ears. From AI to me goes one request, and from me to AI goes what I did and what I heard.](../images/knob_who_two_sides.svg)

Some of the listening doesn't need the box at all, because the same sound code [can run on a computer](43-listen-before-you-flash.md) and save a file.

My tests on the box are on a separate list in the project. The rest of the work doesn't wait for them.

## How a turn goes

From what went well and what went wrong, I would put one turn together like this:

1. AI asks for one thing and says why.
2. You do only that.
3. You say what you did and what you heard.
4. AI measures and compares with the time before.
5. Write the result down before the next request.

If the measurement needs your hand on a knob, steps 2 and 4 happen at the same time. One request at a time is a rule to aim for, because my own notes from the hum hunt often list several checks at once.

Here are three real turns, from when the echo was too quiet and had lost its high tones. The first one breaks step 2.

![Three turns on the way to an echo with all its high tones. Turn 1: I put in a 20k resistor instead of 3.6k and took the first capacitor out. By ear there was little noise, but the echo was still a bit too quiet. AI measured 16 to 17.5 dB more than at the start, and high tones still about 12 dB weaker than low ones. Turn 2: I took the second capacitor out. AI measured no change, and single tones showed the same loss at the codec's input. Turn 3: I took the third capacitor out. AI measured that the high tones were back, even within 0.5 dB from 63 Hz to 16 kHz. Turn 1 changed two things at once. The louder echo probably came from the resistor work, but that isn't proven.](../images/knob_who_three_turns.svg)

After the first turn I heard little noise and an echo that was still a bit too quiet. The measurement added that the high tones were as weak as before against the low ones, so a fault was still there. The capacitors belonged to [a microphone that I don't use](14-microphone-on-my-line-input.md).

The first turn also shows why one change at a time is worth the trouble. Between two measurements I had changed both a resistor and a [capacitor](glossary.md#capacitor), and the echo came back much louder. It was probably the old resistor or its solder joint, but that isn't proven.

## When the numbers need an ear

My box had a hum made of two tones, a high one at 689 Hz and a low one at 100 Hz. [The cause was in the program](01-hum-from-my-own-code.md), and AI recorded three versions of a fix with the same cables and knob positions. Which one is the best?

![Bars of measured level in dBFS for three versions of a program that make a hum quieter. The 689 Hz tone: A -59.6, B -57.5, C -82.1, so C is the quietest. The 100 Hz tone: A -61.6, B -87.8, C -57.3, so B is the quietest. All noise together: A -50.5, B -50.2, C -48.8, almost the same. A repeat agreed within 0.5 dB, so A and B are equal there. By ear I chose C, because the 689 Hz tone annoyed me most. While the processor waits, A calls an empty function, B does useless work and C counts to 1,000. B also needs the watchdog timers off. Without a fix: 689 Hz -42.3, 100 Hz -46.5, all noise -37.9. Measured in one series, with VOLUME full.](../images/knob_who_three_versions.svg)

*The levels are in [dBFS](glossary.md#dbfs), decibels below the loudest level a recording can hold.*

The numbers can't answer that. C is the quietest at 689 Hz, B at 100 Hz, and all the noise together is almost the same. B also had a fault of its own: it needed the *watchdog timers*, which notice a frozen program, switched off.

So AI made the recordings louder, all by the same amount, and stopped there. I listened and chose C, because the 689 Hz tone annoyed me most.

The goal written down before the test said the opposite. It wanted 100 Hz at least 30 dB lower and 689 Hz only 15. C would have failed it, so the goal was changed after I listened, and not the sound.

## When the ear needs numbers

The chosen version takes more of the processor's time, and if a piece of sound isn't ready in time, there can be a gap. The hardest moment is a turn of TIME, the knob that sets the distance between the repeats. AI couldn't turn it, and I couldn't see how close to a gap we were.

So I turned TIME from end to end 78 times in five minutes, while the box reported its slowest piece of sound every half second. I heard no gaps. But 35 of the 595 reports had a piece that was late, the worst one at 129 % of its time. Without anybody at the knob the worst was 105 % in two minutes.

By ear alone I would have said that everything is fine. The program counted no gaps either, because [finished pieces wait in line](27-audio-deadline.md) and cover for a late one. But the numbers also show what I couldn't hear: there is no safety margin left.

## Where it went wrong

One test in the same hum hunt was to short the input, which means joining its signal contact to ground so that nothing comes in. The notes said that the hum was gone.

![Three rows. In the notes: input shorted, the hum is gone, so it comes from outside, so look at the mixer and its cables. Really done: output shorted, the hum is gone, but then any sound is gone, whatever makes it, so the test says nothing about the source. Done again: input shorted, the hum stays, so it comes neither from the input nor from its cable, so look inside the box, and that was right.](../images/knob_who_wrong_jack.svg)

But the output had been shorted, not the input. The conclusion in the notes was logical, and the next tests were planned around the mixer and its cables. From the computer nobody can see which jack a plug is in, so AI can only be as right as what it is told. The [whole hunt](03-unplug-it-until-it-goes-quiet.md) has two more wrong turns.

Another time the order was wrong. When the echo was missing after power-on, the start of the audio chip was changed twice, and only then were the messages of a silent box read, and they showed that [the program had muted itself](39-one-stray-letter.md). So what can be read without me should be read first.

## What to write down

These are the things that were missing in the notes, or that saved us a mistake:

| Write down | Why |
|---|---|
| What is plugged in, and what powers the box | It was not written down for one recording of the hum, so I can't repeat that recording exactly |
| Every knob position, on the mixer too | The mixer's gain was missing for one recording of my sampler, so [a loss of 23 dB](09-where-did-my-volume-go.md) is only a strong hint |
| What I did during a measurement | The clip light was on in 4 of 235 reports. That was me, sending a loud sound into the box to test the light |
| How many times I tried | After the repair of the missing echo I noted that it works after power-on, but not how many times I had switched it on |
| Who checked it and how | "Measured", "heard", "calculated" and "not tested" are four different things |

The last row is easy to forget when the numbers look good. The readings of my expression pedal were right, and the notes still said "not yet judged by ear" until I had listened to it.

## A text for your assistant

You can paste this at the start of a session. It collects the rules from this page and adds a few for safety. Change it to fit your box.

```text
You write the program and measure. I do everything that needs hands or
ears, and I decide how it should sound.

Before a test:
- First check what you can read or measure without me.
- Ask me for one thing at a time. Name the knob, jack or wire as it is
  written on the box, and say where to put it.
- Say what you want to find out and what each result would mean.
- If you can't reach the box yourself, tell me what to run and wait
  until I paste the result. Never make up a reading.
- Before you play a sound, restart the box or load a program, ask me to
  turn the speakers down and take the headphones off. Wait for my
  answer.
- Start every test tone quietly, at -20 dBFS, and ask before you make
  it louder. Never go above -6 dBFS.
- Before I touch a wire, remind me to turn the speakers down, switch
  the power off and unplug USB.

After my answer:
- Repeat what I did, what is plugged in and where the knobs are.
  If something is missing, ask. Don't guess.
- Compare with a measurement from before the change, with the same
  cables and knob positions.
- Write down the result, who checked it and how: measured, heard,
  calculated or not tested. Say what the test does not prove.
- If it's about the sound, give me recordings made louder or quieter
  by the same amount, and let me choose.
- Don't call a sound good before I have heard it.
```

For your side of the talk, there is [a short form for one test](03-unplug-it-until-it-goes-quiet.md#going-deeper) on the page about the hum hunt.

## Check it on your bench

Try one turn on something harmless, such as a knob that your program reads. **Turn the mixer down and take the headphones off first**, because loading a program can make a loud thump.

1. Ask your assistant to make the program print the readings of all knobs, with their names. If it can't reach your board, load the program yourself and copy the lines from the serial monitor into the chat.
2. Put one knob at one end, then in the middle, then at the other end. Each time say where it is before you look at the number.
3. Compare. A healthy knob goes from near the lowest number to near the highest, and the others stay almost still. [A small tremble](20-knobs-that-stand-still.md) is normal. The middle doesn't have to be exactly half. If the number goes the wrong way or another knob moves, you have found a mistake in the wiring, in the program or in your report.
4. Bring the mixer up slowly, turn the knob while something plays, and say what you hear. A knob with perfect readings can still be unpleasant to play.

## Where this comes from

All in the public [DubVoxBox](https://github.com/jakubthedeveloper/DubVoxBox) repository:

- [The checklist of the tests](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/device/stage-2.md), where every line says who checked it and how
- [Testing on the hardware](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/hardware-testing.md), how the mixer and the computer are connected
- [The device plan](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/DEVICE_PLAN.md), with my tests in section 6
- [Steady CPU load](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tasks/D09-steady-cpu-load.md), the three versions, the changed goal and the test with TIME
- [The clip light](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tasks/D10-clip-led.md), tested by me and by AI at the same time
- [Analog notes](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/analog/README.md), the capacitors and the hum
- Commits: [the wrong shorting test](https://github.com/jakubthedeveloper/DubVoxBox/commit/3ecb345) and [its correction](https://github.com/jakubthedeveloper/DubVoxBox/commit/37b5e76)

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If you and your AI now know who turns the knob, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/42-who-turns-the-knob.md>
