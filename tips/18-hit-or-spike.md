# A hit or just a spike?

> **In short:** My drum synth could play a drum that nobody hit, because it only checked how high the signal from the pad was. Now it also checks if the signal lasts. It watches for about 3 ms and wants the second half to be still strong. In the program's tests a short spike and a sudden jump stay silent, and a light hit still plays.

## What I heard

RudeBox is my drum synthesizer. I hit a pad with a stick, and an ESP32 (a small processor) makes the sound.

It had false triggers, which means drums that nobody played. RudeBox plays one sound at a time, so a false one also cuts off the drum that is still ringing.

## What was going on

A pad gives a small voltage when you hit it. The *[codec](glossary.md#codec)* (the chip that turns sound into numbers and back) measures it 44,100 times a second. The program gets these numbers and has to decide which of them are a hit. How the pad gets to the codec is in [How do I connect a drum pad to an audio board?](17-connecting-a-drum-pad.md).

Electrical noise comes through the same wire. It can be as high as a real hit, so the height alone doesn't tell them apart. What differs is what comes next. A pad keeps trembling for a moment after the stick, and a spike is over at once.

## What I tried

My program has had three rules, one after another. Here is what each of them does with the same three waves:

![Three example waves with the same highest number, 1000. The spike is one high number and then zero. The jump falls at once to 150 and stays there. The hit trembles and fades slowly. Rule 1, the highest number is 120 or more: all three play a drum, so the spike and the jump are wrong. Rule 2, 8 numbers in a row or 0.18 ms stay at 100 or more: the spike is silent, the jump still plays, the hit plays. Rule 3, in use, 128 numbers or 2.9 ms with a strong second half: only the hit plays. Example waves, not recordings. The decisions are calculated with the rules of the program.](../images/how_loud_or_how_long.svg)

The first rule asked only how loud it was. I could have raised the limit, but then the soft hits go first, and a high spike still gets through.

The second rule waited for 8 numbers in a row. That is enough to refuse a spike, but not a jump, when the voltage changes suddenly and then settles a little higher. For 8 numbers a jump looks just like a hit.

## What I changed

I made the program watch longer, 128 numbers instead of 8, and look at the second half on its own. It starts when a number reaches 180, and then it checks three things:

![The jump and the hit over the 2.9 ms that the program watches, drawn without the sign of the numbers, with the second half marked. At least 48 of 128 numbers must reach 100: the jump has 128, the hit 122. At least 16 of them must be in the second half: the jump has 64, the hit 61. The highest number of the second half must be at least 20 percent of the highest of all: the jump has 15 percent and fails, the hit 92 percent and passes. So the jump is silent and the hit plays a drum. Example waves, the counts are calculated.](../images/the_second_half_decides.svg)

The last check is the one that catches the jump. It doesn't ask for a fixed level but compares the end of the wave with its own beginning, so it works the same way for soft and hard hits.

Not all 128 numbers have to be high, because a trembling wave goes through zero again and again.

The tests send a spike, a jump and a light hit through the real detector code on a computer. The first two are refused and the hit is accepted.

## One press, two drums

There is another way to get a drum too many: one real hit that counts twice.

I found it with a push button that I used for testing instead of the pad. One press could play a drum and, about 40-50 ms later, a second one, almost silent. It was enough to restart the sound and cut the first drum short.

The input has a [capacitor](glossary.md#capacitor), which lets only changes through. After a press the signal goes back through zero and then swings weakly to the other side. In the quiet moment around zero the program thought that the hit was over.

![An example wave of one press. It goes far above the drawing, is back at zero after about 20 ms and then swings weakly to the other side for more than 100 ms. A drum can start from 180, up or down, and quiet means below 120. Without a lock the program is ready again after about 24 ms, and in this example the weak swing plays a second drum at about 40 ms. With a 60 ms lock it stays locked until the swing is quiet, at about 112 ms, and there is only one drum. Example wave drawn after a measurement, the times are calculated for it.](../images/one_press_two_drums.svg)

In a separate version of the program, on the branch `button-trigger-polarity`, it stays locked for at least 60 ms after every hit, and then until the signal is quiet. With the button, one press gives one drum.

Letting the button go played a drum too. It makes the same wave upside down, so the same version checks which way the wave goes. It is set for my button, so with a pad set `TRIGGER_POLARITY` to `Any`.

## Why this way

The price is time. The program has to wait 2.9 ms to see if the signal lasts, and the drum waits with it. A shorter wait would let more jumps through. A key has the same problem, because its contact bounces, see [Sixteen keys on two wires](24-sixteen-keys-on-two-wires.md).

The 60 ms lock has a price too. A second hit within that time is swallowed, so the version with the lock can play at most about 15 hits a second.

And a soft hit that fades too fast is refused like a spike, in both versions.

### What still gets through

The program can refuse only what looks different from a hit. A jump that stays above 180 passes, because the program starts watching again right after its first no, and by then the peak is gone (calculated).

A touch on the board's own microphone can also play a drum, because it is joined to the same input. The cure for that is in [The microphone hiding on my line input](14-microphone-on-my-line-input.md#the-same-microphone-in-a-drum-synth).

## Check it on your bench

RudeBox can print what it sees. If you write your own detector, print the same numbers, because they tell you which check says no.

Turn the mixer down first. You don't need the sound here, because the log shows every accepted hit.

1. Take [the version with the lock](https://github.com/jakubthedeveloper/RudeBox/tree/c9265a7). In `include/app_config.h` set `LOG_TRIGGER_VALIDATION` to `true` and, for a pad, `TRIGGER_POLARITY` to `HitDetector::TriggerPolarity::Any`. Load the program with `pio run -t upload` and open the monitor with `pio device monitor -b 115200`.
2. Leave the pad alone and switch things on and off nearby, for example a lamp. Every signal that reaches 180 is printed. `triggerAccepted` should be 0 each time, or nothing should appear at all.
3. Hit the pad softly, then normally, then hard, with a second between hits. `triggerAccepted` should be 1.
4. Compare your numbers with these:

![What the log prints for four example signals. Spike: triggerAccepted 0, validationMax 1000, activeSamples 1, tailMaximum 0, tailActiveSamples 0, refused as it should be. Jump: 0, 1000, 128, 150, 64, refused because the tail is under 20 percent of the highest number. A soft hit that fades fast: 0, 249, 45, 94, 0, refused too, and the steps below help if you want it. Normal hit: 1, 1000, 122, 916, 61, accepted, and if nobody hit the pad, look for the cause. Needed: activeSamples 48, tailActiveSamples 16, tailMaximum 20 percent of validationMax. Calculated for example waves, not recorded.](../images/hit_log_side_by_side.svg)

One signal can be printed twice, first when it starts and again when the decision is made. If a group with `triggerCandidate` 1 is followed at once by one with 0, read the second.

- **Soft hits are refused:** lower `TRIGGER_FOLLOW_THRESHOLD` (100) in small steps and repeat step 2 after each one, because every step also lets more noise in. If a soft hit isn't printed at all, lower `TRIGGER_PRE_THRESHOLD` (180) the same way, but not below 120.
- **Drums that nobody played are accepted:** the signal lasts like a hit, so look for the cause outside the program. Check the cable, the [ground](glossary.md#ground) and the microphone on the board.
- **One hit gives two drums:** make the lock longer (`RETRIGGER_HOLDOFF_MS`), in small steps, because hits closer together than the lock are swallowed.

These limits are from my box. With another pad or another input [gain](glossary.md#gain), expect other numbers.

**If you want to test with a button, connect it where the pad goes, never straight to LINE IN.** The parts in between [protect the input](13-protecting-an-input.md).

Set the flag back to `false` when you finish.

## Going deeper

**The rule in code.** `tail` is the second half, from number 64 on. All sizes are without the sign, and the largest possible one is 32,768.

```cpp
hit = activeSamples >= 48          // numbers of 100 or more, out of 128
   && tailActiveSamples >= 16      // the same, only in the tail
   && tailMaximum >= maximum * 0.20f;
```

**When the drum really starts.** The program gets the numbers in [blocks](glossary.md#block) of 256, which is 5.8 ms. If the 128 numbers end in the same block in which they started, the check adds no delay. If not, the drum starts one block later. On average that gives the same 2.9 ms (calculated).

**When it is ready again.** In the version with the lock, it is ready after the first whole block below 120 that ends when the 60 ms are over. Without the lock, the first such block after the hit is enough. A pad that rings for longer keeps the program locked for longer.

**Which way the wave goes.** The version with the lock adds up all 128 numbers with their signs and looks at the sign of the sum. The first number can't be trusted, because the codec's own filter wobbles both ways just before a sharp edge.

How the strength of an accepted hit becomes loudness and pitch is in [From a hard hit to an expressive sound](19-from-a-hard-hit-to-an-expressive-sound.md).

## Where this comes from

- RudeBox, the version with the lock, on the branch `button-trigger-polarity`: [src/hit_detector.cpp](https://github.com/jakubthedeveloper/RudeBox/blob/c9265a7/src/hit_detector.cpp), [include/app_config.h](https://github.com/jakubthedeveloper/RudeBox/blob/c9265a7/include/app_config.h) and [README.md, section Trigger polarity](https://github.com/jakubthedeveloper/RudeBox/blob/c9265a7/README.md#trigger-polarity)
- The same version: [the tests](https://github.com/jakubthedeveloper/RudeBox/blob/c9265a7/test/test_audio_signal_path/test_audio_signal_path.cpp) with the spike, the jump and the light hit
- The steps as commits:
  - [245713c](https://github.com/jakubthedeveloper/RudeBox/commit/245713c): only the height
  - [a67f102](https://github.com/jakubthedeveloper/RudeBox/commit/a67f102): 8 numbers in a row
  - [1cadf1e](https://github.com/jakubthedeveloper/RudeBox/commit/1cadf1e): 128 numbers and the second half
  - [c9265a7](https://github.com/jakubthedeveloper/RudeBox/commit/c9265a7): the 60 ms lock and the direction of the wave, on that branch

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If your pad no longer plays drums that nobody hit, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/18-hit-or-spike.md>
