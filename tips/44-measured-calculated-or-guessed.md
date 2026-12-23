# Measured, calculated or guessed?

> **In short:** A number in your notes can come from a meter, from a calculation or from a guess, and written down they all look the same. An AI assistant that reads the notes can't tell them apart either, so it can build on a guess as if it were measured. So my echo box has a file of facts with the source next to each one, and when a new measurement disagrees, the old line should be corrected in the same place.

## The question

DubVoxBox is my echo and reverb box for voice and melodica. I built the box, made the decisions and tested it. AI wrote most of the code and the notes and ran many of the measurements.

A project like this collects numbers quickly: which pin is free, how much memory there is, what a pedal reads. An AI assistant usually starts a new conversation without knowing what came out of the last one, so it needs them in writing. I need them too when I come back to the box with a soldering iron.

But can I trust the number that I read there?

## Four marks

It depends on where the number comes from. My notes on the analog part have a rule at the top: every number is marked as calculated or measured. Facts from documents have the page next to them, and what nobody has checked says so.

![A table with four rows: the mark and what stands behind it, a line from my notes, and how it can still be wrong. Measured, a meter, a recording or a test: an empty pedal jack reads 255. It can be wrong if the setup was different or the test was wrong. Calculated, a formula and its inputs: the pedal reads about 52 with the heel down, and measured later it was 75. It can be wrong if one of the inputs is not what you think. Datasheet, a document and its page: GPIO34 to 39 can only listen, ESP32 datasheet, page 61. It can be wrong if it describes another version of the part or the board. Assumed, nobody has checked it: my DI box, used in reverse, adds about 20 dB without load, like a typical one. Anything can be wrong, so check it before you build on it.](../images/facts_four_marks.svg)

The last mark is the most useful one. My notes don't say which model my [DI box](glossary.md#di-box) is, so the 20 [dB](glossary.md#db) is what a typical one gives in reverse, with nothing connected behind it. As long as the line says that, nobody takes it for a property of my box.

## What the measurements did to the numbers

These three numbers were written down first and measured later:

![Three scales, each with the expected number in gray above the line and the measured one in blue below it. How much of its time the processor needs for the sound: estimated 80 to 100 percent, measured 126 to 137. Above 100 the sound has holes. The pedal with the heel down and its knob at minimum, on a scale from 0 to 255: calculated 52, measured 75. The echo against the direct voice at 1 kHz: calculated about minus 7 dB, measured minus 35, and minus 8 after the faults were repaired. All measured on DubVoxBox. The load is the average in each test, before the program was built for speed and with only the effects running.](../images/facts_expected_and_measured.svg)

**The time for the sound** was an estimate. AI counted the steps in the code and got 80 to 100 % of the time that the processor has. That sounds as if it just fits. In the measurement every piece of sound was late, so the echo would have been full of holes. The estimate was marked as not verified on the device, and the test was done before the effect was connected to any sound. How it got fast enough is in [A millisecond and a half to make the next sound](27-audio-deadline.md).

**The pedal** was a calculation. With 52 in the program, the echo would never close completely: about 16 % of what the SEND knob allows would still go into the echo with the heel all the way down (calculated). The program has the ends from [the readings in the finished box](21-expression-pedal.md).

**The echo** was much weaker than calculated, and here the calculation was fine. The box had two faults, and the distance between the two numbers was the reason to look for them. One of them was [the microphone hiding on my line input](14-microphone-on-my-line-input.md). So keep the calculated number next to the measured one, because the difference can show you a fault.

## A line with a source can be wrong too

One core (processor) of the ESP32 makes the sound and the other reads the knobs. They pass the knob positions [by swapping cards on a table](29-two-cores.md), and the sound must never wait for that swap. A *lock* would make it wait, like a door that only one of them can pass at a time.

AI checked it with the compiler, the tool that turns code into a program, and wrote down that the swap never needs a lock. The line had a source. It was still wrong for my box:

![Before: one line in the file. Fact: the swap never needs a lock. Source: output of the compiler. What the line didn't say: the compiler was asked on its own, without the settings of my program. Then the real program gave a different answer. After: the old line, kept with its condition, and two new ones, put together here. The old line: with the compiler alone, without my program's settings, the swap never needs a lock, for the real program see the next line. The new lines: in my program the swap needs no lock in the memory inside the ESP32, but in the memory outside it takes one. Source: the real program and the library it uses. The swap is how one core hands the knob positions to the other. The lines are in simpler words than in the file.](../images/facts_one_line_corrected.svg)

The next AI agent (a separate assistant with one job), which had to write this code, got a different answer from the real program and stopped. The line and the instructions built on it were corrected, so it cost one interrupted task. The instructions had asked for a check in the code that the swap never needs a lock, and in my program that check could never pass.

The instructions also kept the knob positions in the memory inside the ESP32, for another reason. In the [memory outside](glossary.md#psram) the sound could have waited for the knobs after all.

So a source alone isn't enough. The line also has to say what it is true for: which board, which settings, which knob position.

## When a new measurement disagrees

1. **Find out why before you change the line.** The new test can be the wrong one. In one of my tests the output was shorted, not the input as the notes said, and [the result pointed in the wrong direction](03-unplug-it-until-it-goes-quiet.md#wrong-turn-1-shorting-the-input-removes-it).
2. **Correct the old line where it stands.** In my notes on a hum, the line "it grows with GAIN" stayed where it was, and the correction came much further down. Whoever stops reading at the first one starts from an old mistake.
3. **Keep the old number if it teaches something**, and say what it is now: calculated, replaced, true only for the old version.
4. **Look for everything built on it**: a number in the program, a resistor, the instructions for the AI.

When a document and the board disagree about what is connected where, the board wins. The datasheet of my audio module puts one of the audio clocks on [GPIO5](glossary.md#gpio), and on my board it's on GPIO27. The file has both lines, and the second one says which to use. **This doesn't go for limits, such as the highest voltage.** There the datasheet wins, even if the part has survived more.

## How AI uses the file

The AI agent that answers questions about the hardware has to read the file before its first answer. What it remembers from its training is only a hint where to look. And at the end it has to say if the answer is verified, partly verified or not verified.

![A question about the hardware goes first to the file of facts. If the line is there and fits the case, the answer comes with its source. If it isn't there, the way goes down to the source: a datasheet, the code or a measurement. What the AI remembers only says where to look. What was found goes back up to the file as a new line, and then into the answer. If nothing was found, the answer says: not verified.](../images/facts_question_to_answer.svg)

The way back up matters most, because a fact found once doesn't have to be looked for again. In my project one agent takes care of the file, and a fact goes in only after it was found in a source. What is only assumed stays out of it. Which measurements AI can do and which ones need my hands is in [Who turns the knob?](42-who-turns-the-knob.md)

This doesn't make AI right every time. The wrong line about the swap was written under these same rules. But with the source next to it, it was quick to see what had really been checked.

## Start your own today

Make a file called `FACTS.md` next to your code and copy this into it. The first four lines are examples from my box, so replace them with yours. This is a simpler version of what I use, with everything in one file. My file of facts has only two columns, the fact and its source, and assumed numbers stay in other notes. The rule that AI asks you before it changes a line is a suggestion.

```markdown
# Facts

One fact in one line. Nothing from memory without the mark "assumed".
Marks: measured, calculated, datasheet, assumed.

| Fact | Mark | Source | True for |
|---|---|---|---|
| The empty pedal jack reads 255. | measured | read in the box, DATE | 3.9 kΩ pull-up to 3.3 V |
| The pedal reads 75 with the heel down. Calculated: 52. | measured | read in the box, DATE | M-Audio EX-P, its knob at minimum |
| GPIO34 to GPIO39 can only listen. | datasheet | ESP32 datasheet 5.3, page 61 | the classic ESP32 |
| The DI box, used in reverse, adds about 20 dB. | assumed | a typical DI box, model not known | nothing connected behind it |
| | | | |
```

Then tell the AI about it. Put this into the file that your assistant reads at the start, for example `CLAUDE.md` or `AGENTS.md`:

```markdown
## Facts about the hardware

- Read FACTS.md before you answer a question about the hardware or change code that depends on it.
- What you remember is only a hint. Look it up in a datasheet, in the code or on the device, and give the source.
- If you can't check it, say "not verified". Never build on a line marked "assumed" without telling me.
- Add a new fact as one line: fact, mark, source, what it is true for.
- If a new result disagrees with a line, tell me both numbers before you change the line.
```

If you use a chat in the browser, paste both texts at the start of the conversation.

Don't copy everything into the file. A number that anybody can read in the program in a second doesn't need a line. The size of the program changes with every version, so if you write it down, name the version.

## Check it on your bench

You need your notes, the program and, for step 3, a [multimeter](glossary.md#multimeter).

1. Pick five numbers that your box depends on: a supply voltage, a pin, a resistor, the length of a buffer, the level at an input.
2. Ask about each one: how do I know? If the answer is "I read it somewhere", the mark is "assumed".
3. Start with the assumed number that can do the most harm. **If a wrong voltage could damage a part, measure it before you connect that part**, however sure the note sounds. Leave the part unconnected, set the multimeter to DC voltage and measure between ground and the wire that will go to the part. Do this only on low voltage, never inside a device with mains.
4. Measure or look up the rest when you are about to build on it.
5. For this step you need the file and the text for the AI from [the section above](#start-your-own-today). Start a new conversation with your AI assistant and ask for a number from the file. It should give you the number together with its source.
6. Now ask for one that isn't there. A good answer is "not verified", or a page that you can open and check. A number without a source is a guess, even when it sounds sure.

If step 5 fails, the assistant probably didn't read the file. Ask it which files it has read.

## Going deeper

**The line about the swap in technical words.** The old one said that a `std::atomic<uint32_t>` is always lock-free with the compiler for my board. That came from the compiler without the settings of the project. The real build adds `-mdisable-hardware-atomics`, because the libraries are built for a board with PSRAM. Then `is_always_lock_free` is false, and `exchange` becomes a call to a function in ESP-IDF, the system under Arduino on the ESP32. That function looks at the address: in the internal memory it does the swap without a lock, and in PSRAM it takes one lock that the whole program shares.

**The order of trust in my project.** For pins and settings, the board comes first, then the official document, then a copy of it from another server. Code from [an older box](https://github.com/jakubthedeveloper/RudeBox) that runs on the same board counts as tested.

## Where this comes from

All in the public [DubVoxBox](https://github.com/jakubthedeveloper/DubVoxBox) repository:

- [`FACTS.md`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/platform/FACTS.md), the file of facts, and [the list of its documents](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/platform/README.md)
- [The notes on the analog part](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/analog/README.md), with calculated and measured numbers next to each other
- [The rules for the AI agent that takes care of the facts](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/.claude/agents/fx-architect.md)
- The line about the swap: [how it was added](https://github.com/jakubthedeveloper/DubVoxBox/commit/0287a79) and [how it was corrected](https://github.com/jakubthedeveloper/DubVoxBox/commit/55aaffa)
- [The estimate of the load](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/FX_CORE_PLAN.md) and [the measurement, section D2](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/device/stage-2.md)

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If you now know which of your numbers to trust, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/44-measured-calculated-or-guessed.md>
