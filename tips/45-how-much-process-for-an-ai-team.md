# How much process does an AI team need?

> **In short:** AI writes most of the code of my echo box, and other AIs can review it before I hear it. The reviews found real mistakes, in the code and in the tasks. The box itself showed others that no review had seen. So choose each step by what can go wrong: a test, a reader or the real device.

## The question

DubVoxBox is my delay and reverb box for voice and melodica. AI wrote most of the code. I built the box, made the decisions and tested it on the real device.

An AI can also play different roles. You open a separate session, give it one job and a page of instructions, and it works only on that. Such a helper is called an agent. One can write the code and another can look for mistakes in it.

It's easy to add one more reviewer. But each one reads the whole change and writes a report, and somebody has to answer it. So how many do you need?

## Two teams

At first every task went through the full team. Its work took too long, so to save time I ran three later tasks on the device with a lighter one: the knobs, the fix for a hum and the clip light.

![Two flows. The full team, by its first rules: a task in writing, a writer who makes tests and code, a test runner, then four reviewers who check the change against the task, against the coding rules, the sound math if it changes, and the fit with the whole project. Mistakes go back to the writer and everybody reads again, up to three rounds. Then the box, if needed. The lighter team: a task in writing, one writer, the tests of this part, one reviewer for the fit with the whole project, and a short test on the box. Mistakes go back to the writer here too.](../images/team_full_and_light.svg)

The full team became narrower on the way. A script ran the tests instead of an agent, and a second round went only to the reviewers who had found something serious. They read only the fix, not the whole change again. The pedal input, added after the three lighter tasks, has no task file at all, only tests and a check on the box.

Three things were the same in both teams. The task is written down before the code, the AI that wrote the code is not the one that reviews it, and I decide what the box should do. How we share the rest is in [Who turns the knob when AI writes the code?](42-who-turns-the-knob.md)

I didn't give the same task to both teams, so I can't say which one finds more. But the project keeps a log of each task, and it shows what kind of mistake each step can find.

## What each step found

![Eight examples from one echo box in three columns. A reviewer found a wrong version of the ESP32 tools written into the task, a test that would have missed a buzz, and a reverb too big for one piece of memory. The real box showed a program that stops at the start because the big memory was not switched on, a hum at 689 Hz because the processor sleeps and wakes, and an echo that was often missing after power-on. My ears decided that a finer way to read the echo was not worth it, and which hum fix to keep: the one that best removed the most annoying tone.](../images/team_who_found_it.svg)

### A reviewer sees what is written

One reviewer caught a test with a blind spot. It checked that the box is silent when it should be, but it filled the place for the result with silence first. So a box that forgot to write its next [block](glossary.md#block) of sound would pass. In the real device the old block would play again and again, and you would hear a buzz. The reviewer found it by breaking the code on purpose and looking at which tests noticed.

Another catch shows that it matters what the reviewer knows. A task named the wrong version of the ESP32 tools. Two reviewers compared the work with the task and the coding rules, and both approved it. The third one knew the whole project and saw that the task itself was wrong.

### Only the box shows what nobody wrote down

When the program first tried to use the [PSRAM](glossary.md#psram) (the big memory chip next to the processor), it stopped at the start. By then 724 tests had passed on the computer and three reviewers had read the first version. The support for that memory was left out when the program was built for the board, and a computer has no such chip to miss.

The missing echo after power-on was similar. The program did exactly what its code said, but [one stray letter on the serial port had muted it](39-one-stray-letter.md).

### A good review can still make the sound worse

This happened with [the hum that was my own code](01-hum-from-my-own-code.md). The fix was a small function in the fast memory inside the chip. The reviewer said it doesn't need to be there for safety, which was true, so it was moved to [flash](glossary.md#flash), the slower storage chip.

![Bars of the 689 Hz tone at the output of the box, measured in dBFS, where longer is louder. No fix: -42.3. The fix in flash, as the review asked: -54.5. The same code in fast memory: -81.5. The reviewer was right that safety does not need the fast memory. The effect on the sound had to be measured.](../images/team_one_word_in_the_code.svg)

The tone came back, and the function went back too. Nobody could read that from the code. It needed a recording.

### Some work is not worth reviewing yet

The echo reads its memory between two stored numbers, and there is a simple and a finer way to do it. The finer one was built, tested and reviewed by four agents. Then I compared sound files of both, made on the computer, and heard no difference. The finer one also took about 9 % more time in a test on the computer, so it was removed. How to get such files is in [Listen before you flash](43-listen-before-you-flash.md).

If your ear will decide, listen to a rough version first, and review only the one that stays.

## What each extra step costs

- Every reviewer reads the whole change, and sometimes reads it again after the fixes.
- A reviewer asked for mistakes often finds small ones too: a long line, a name, a comment. Sort them into those that stop the work and those that can wait.
- My 33 task files have about 99,000 words together with their logs, about as much as a novel. AI wrote them, mostly for other AIs to read.
- Reviewers make mistakes too. Somebody has to decide which remarks to drop, and write down why.

## How to choose

This table is general advice. My examples come from one box, so take it as a starting point. Find the row by asking what happens if the change is wrong.

| What you change | Before the box | On the box |
|---|---|---|
| A text or a name | Read it once | Nothing |
| How a knob feels, how long the reverb is | The tests still pass | Compare two versions by ear |
| A new light, button or screen | Tests and one reviewer | Use it for a few minutes while the sound plays |
| Echo that feeds itself, filters, loudness | Tests and a reviewer who checks the math | Headphones off, volume down, then turn every knob to both ends |
| Memory, timing, two cores, pins | A written task, and a reviewer who knows the whole project and the chip | Switch it on and off a few times, then a long run while you turn the knobs |
| Something that can hurt ears, a speaker or saved work | Two reviewers with different jobs | Speaker turned down, or disconnected with the power off, and a copy of the data first |

When in doubt, and when nothing can get hurt, start with less and let the faults tell you what to add.

![A flow, general advice. A fault got through: who could have found it? If a computer, because it is a number or a yes or no, add a test. If a reader, because it shows in the code or the plan, add one point to the reviewer's list. If only the device, because it is about power, wires, time or how it sounds, add it to a short box test that is the same each time. Later ask if the reviewer's point or the box check has found anything useful. If not for a long time, keep it only for risky changes. Tests stay, and so do checks that protect ears and speakers.](../images/team_which_step_to_add.svg)

## Check it on your bench

**Turn the volume down before you start a new program for the first time.** Don't wear headphones for the first test.

1. If you have one chat and no tests, open a new chat. Paste the task, the changed code, the name of your board and its pins, and [the reviewer's text](#a-reviewer-in-a-few-lines). Fix only what it calls blocking.
2. For your next five changes write one line each: what was wrong, and who found it (a test, a reviewer, the box or your ears).
3. Test your tests. Ask the AI to break one thing on purpose in a copy of the code, for example to remove a fade, and run the tests **on the computer only**. If they all still pass, that fault can get into your box unseen.
4. Give the same change to a reviewer who sees only the task, and to one who also gets the plan and [the facts about your board](44-measured-calculated-or-guessed.md). Compare what they find. Do it with a few changes. If one of them never adds anything, keep the other.
5. Put a simple version in the box early, even if it only passes the sound through. Power, wires and memory get their first test then, and not at the end.
6. Set a limit. My rule was three rounds of review, and then the question comes to me.

## Going deeper

### A reviewer in a few lines

These are short instructions in the spirit of the ones in my project. The full files are linked below.

```text
You review one change. You did not write it, and you don't edit files.
Read the task, the change and the code it touches.

Check only this:
- Does it do what the task says, with the same numbers and units?
- For each test: if this behavior broke, would the test fail?
- Memory, timing and pins: compare with the facts file
  or the list of pins and parts I gave you, not with what you remember.
- Is the task itself wrong? Say so.

Blocking: a bug, a missing or blind test, a broken limit of the board.
Minor: everything else. Minor remarks never stop the work.

For each remark: file and line, what is wrong, how to fix it.
End with APPROVE or CHANGES REQUESTED.
```

The line about the task itself matters. A reviewer who may only compare the code with the task can't see a mistake in the task.

### More rules of the full team

- A task has about 8 to 10 points to check and about 500 changed lines. A bigger one is split.
- Each round is saved in git, so the next one can show only the difference.
- A reviewer who approved comes back only if a fix touches the thing they check.
- The reviewer for the whole project gets the list of what the sound reviewer has already checked, and doesn't check it again.

## Where this comes from

All in the public [DubVoxBox](https://github.com/jakubthedeveloper/DubVoxBox) repository:

- [The agents](https://github.com/jakubthedeveloper/DubVoxBox/tree/main/.claude/agents) and [how the full team works](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tasks/README.md), in its narrower form
- The lighter team at work: [the hum](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tasks/D09-steady-cpu-load.md) and [the clip light](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tasks/D10-clip-led.md)
- The logs with the mistakes: [the wrong version](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tasks/T00-project-skeleton.md#log), [the blind test](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tasks/T03-silent-box.md#log), [the memory for the reverb](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tasks/T15a-plate-algorithm.md#log), [the memory that was not switched on](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tasks/D01-core-memory.md#log) and [the finer echo](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tasks/T10-delay-building-blocks.md#log)
- [The missing echo, found on the box](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/device/stage-2.md#the-silent-wet-path-after-a-power-on)

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If this page helped you decide how many reviewers you need, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/45-how-much-process-for-an-ai-team.md>
