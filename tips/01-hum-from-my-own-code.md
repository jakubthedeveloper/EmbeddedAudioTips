# The hum that was my own code

> **In short:** My echo box hummed because its processor fell asleep between jobs, hundreds of times a second. Now a short counting loop in fast memory keeps it awake, and the main tone is about 40 [dB](glossary.md#db) quieter (measured). The price is processor time.

## What I heard

DubVoxBox is my delay and reverb box for voice and melodica, built on an ESP32 (a small processor board). Its output had a steady hum, even with nothing plugged in and with the echo and reverb at zero, and it got louder with the VOLUME knob.

I recorded it and found two tones with their overtones: **689 Hz**, close to the F at the top of the treble staff, and a much lower one at **100 Hz**.

I suspected the power adapter, the ground wiring and my own analog board, but it was none of them. The hum disappeared when I held the ESP32 in reset, which stops the program. It was still there when I listened straight from the headphone socket of the ESP32 board, without my analog board.

The whole hunt is in [Unplug it until it goes quiet](03-unplug-it-until-it-goes-quiet.md), and [What is that hum?](02-what-is-that-hum.md) shows how a frequency leads to its source.

## What was going on

Both tones match something that my program does over and over:

- It handles sound in small packets (blocks) of 64 [samples](glossary.md#sample). At 44,100 samples a second that makes 689 blocks a second, exactly the higher tone.
- It reads the knobs every 10 milliseconds, so 100 times a second, which fits the lower tone.

The ESP32 has two cores (two processors in one chip). When a core has nothing to do, the system stops it until the next job arrives, and a sleeping core needs less current than a working one. So the current goes down and up again with every block and every knob reading. Do that 689 times a second and you get a 689 Hz tone, only in the power supply instead of in the air.

![Two curves of supply current over five audio blocks, marked as an illustration. In the upper one the core sleeps after each block and the current drops every time. In the lower one the core stays awake and the current is almost flat.](../images/sleeping_and_awake_current.svg)

On my board the codec (the chip that turns numbers into sound and back) sits in the same module as the ESP32 and they share one 3.3 V supply pin, so the pulses probably get into the sound that way.

## What I tried

I started with a crude test and gave each core an extra task that does nothing, forever, whenever there is no real work. By ear the hum was gone, so the cause was in my code. I didn't want to keep it that way, because it needed the watchdogs switched off (the timers that notice when a program hangs) and it blocked the system's own housekeeping.

Next I tried an *idle callback*, a small function that the system calls whenever a core has nothing to do. The watchdog and housekeeping still work with it.

![Two flows. Without the fix a core with no work sleeps until the next job and the current drops. With the fix it counts to 1,000 in fast memory, answers "call me again" and repeats this until the next job, so it stays awake.](../images/keep_the_core_awake.svg)

Just answering "call me again" made 689 Hz about 17 dB quieter. With the counting it was about 40 dB quieter.

Then I lost it again. The function was in IRAM (fast memory inside the ESP32), and a code review said it doesn't have to be there for safety, so I moved it to flash (the big storage chip). That was true, but the tone came back and was only 12 dB quieter than with no fix at all. I moved the function back to IRAM and the tone dropped again.

So it's not enough to keep the core awake, it also matters how the core passes the time.

## What worked

The final version is that callback on both cores, with the counting, in IRAM.

![Bars of measured level for three firmwares. At 689 Hz: no fix -42.3, busy tasks -57.5, final callback -82.1 dBFS. At 100 Hz: -46.5, -87.8 and -57.3. All noise together: -37.9, -50.2 and -48.8.](../images/hum_levels_by_firmware.svg)

The numbers are in [dBFS](glossary.md#dbfs) (decibels below the loudest level a recording can hold), so −82 is much quieter than −42. All recordings were made with the same setup.

With the final version 689 Hz is 40 dB lower, which means a signal a hundred times smaller. 100 Hz is 11 dB lower, so it's weaker but not gone.

## Why this way

The busy tasks were much better at 100 Hz and the final version is much better at 689 Hz. All the noise together is almost the same, only 1.4 dB apart. I listened to the recordings and chose the version that removes 689 Hz best, because that tone annoyed me most. It also keeps the watchdog. How the numbers and my ears shared this choice is in [Who turns the knob when AI writes the code?](42-who-turns-the-knob.md)

It costs processor time, because [each block has to be ready before the next one arrives](27-audio-deadline.md). There were no gaps in the sound, because finished blocks that wait in line cover for a late one, but there is no safety margin left.

![Bars of the time that the slowest block of each half second takes, as a part of the 1.45 milliseconds it has. Without the fix: usually 80 percent, at worst 94. With the fix: usually 92, at worst 105, and 129 while turning the TIME knob, which was not turned without the fix. The next block arrives at 100. Finished blocks waiting in line covered the late ones, so there were no gaps.](../images/block_time_budget.svg)

## Check it on your bench

**Turn down the mixer or the headphones before you reset or reprogram the board**, because it may thump. Don't move the volume knob on the box, or the hum will change with it.

1. Divide your [sample rate](glossary.md#sample-rate) by your block size, for example 44,100 / 64 = 689. If your hum has [that frequency](02-what-is-that-hum.md), suspect your own program. Do the same for anything else that repeats, but remember that 100 Hz can also be the 50 Hz mains, doubled.
2. Listen while the board is stopped. With the mixer down, hold the reset button and bring the level up slowly. If the hum is gone, it comes from the running board. Turn the level down again before you let go.
3. Try the cheap fix first, which is the callback below without its counting loop. On my box it gave the first 17 dB and cost almost nothing: the slowest block took 94.6 % of its time instead of 94.1 %. Record with and without it, with the same cables and knob positions. If the tone drops, sleep is at least part of the cause.
4. Add the loop only if you need more, then measure how long your blocks take and listen for gaps while you turn every knob.

## Going deeper

### The code

This is the fix, slightly shortened. It uses the ESP-IDF idle hooks, which are also available in Arduino-ESP32 3.x:

```cpp
#include <freertos/FreeRTOS.h>
#include <esp_attr.h>
#include <esp_freertos_hooks.h>

bool IRAM_ATTR keepAwake() {
    for (uint32_t i = 0; i < 1000; ++i) __asm__ __volatile__("nop");
    return false;  // false: call me again, do not stop the core
}

bool keepCoresAwake() {
    for (UBaseType_t core = 0; core < portNUM_PROCESSORS; ++core) {
        if (esp_register_freertos_idle_hook_for_cpu(keepAwake, core) != ESP_OK) return false;
    }
    return true;
}
```

Call it once, at the end of `setup()`, and check the answer:

```cpp
if (!keepCoresAwake()) Serial.println("idle hook failed: the cores may still sleep");
```

For the cheap version, delete the `for` line. The callback must never block.

The system's idle task stops the core with the `WAITI` instruction, but only if every registered callback returned `true`. One `false` keeps it running.

**In an ordinary Arduino sketch this may do nothing on core 1.** Arduino runs `loop()` there. If your `loop()` never waits, core 1 is always busy, so it doesn't sleep and the callback never runs. DubVoxBox deletes the Arduino loop task at the end of `setup()`.

### Every variant

All levels are in dBFS, at the box output through a mixer, VOLUME full.

| Firmware | 689 Hz | 100 Hz |
|---|---|---|
| No fix | −42.3 | −46.5 |
| Trial: a busy task on each core, watchdogs off | −57.5 | −87.8 |
| Callback that returns at once | −59.6 | −61.6 |
| 1,000 passes, in flash | −54.5 | −57.0 |
| 1,000 passes, in flash on core 0 and IRAM on core 1 | −68.2 | −55.9 |
| **1,000 passes, in IRAM on both cores (final)** | **−82.1** | **−57.3** |

The mixed variant cost the audio core almost nothing (its slowest block took 94.3 % of its time), but I preferred the sound of the last one.

The project's build now fails if the callback is not in IRAM, so a later change can't quietly bring the tone back.

## Where this comes from

All in the public [DubVoxBox](https://github.com/jakubthedeveloper/DubVoxBox) repository:

- [The task: steady CPU load](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tasks/D09-steady-cpu-load.md), with the log of every round
- [Analog notes, section "Hum"](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/analog/README.md#hum-2026-12-20), with the hunt and an earlier recording of the trial (a separate series, so its numbers differ a little)
- [Platform facts](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/platform/FACTS.md), for the idle task, the watchdog and IRAM against flash
- [`steady_load.cpp`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/lib/fx_device_drivers/src/steady_load.cpp), the fix
- Commits: [the first callback](https://github.com/jakubthedeveloper/DubVoxBox/commit/1fbc405), [the version in flash](https://github.com/jakubthedeveloper/DubVoxBox/commit/06e75da), [back in IRAM](https://github.com/jakubthedeveloper/DubVoxBox/commit/bf79b34)

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If your box is quieter now, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/01-hum-from-my-own-code.md>
