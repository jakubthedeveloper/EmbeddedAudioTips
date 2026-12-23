# Stuttering when sounds overlap

> **In short:** My sampler played one sound well, but it stuttered when several played at once. The program handed every single [sample](glossary.md#sample) (one number of the sound, 44,100 of them make a second) to the audio output in a separate call, and with more sounds there was probably no time left for that. Now it collects 128 samples and hands them over in one call, and the stutter is gone. The price is a delay of up to 2.9 ms.

## What I heard

Samplotron is my sampler, built on an ESP32 (a small processor board) and played from pads and MIDI. One sound at a time was fine. When I played other sounds over a drum loop, the music kept breaking up.

I recorded it through a mixer, first the drum loop alone and then with the other sounds. In the recording the wave had sudden jumps, many of them about 50 ms apart, and most of them came while the sounds overlapped. The drums also lost time. Short pieces of the recording were compared with the file, and within four seconds the drums fell about a tenth of a second behind:

![Chart of how far the drum loop in the recording is behind its file, at four places. At the first measured place, 0.9 s into the loop, counted as 0. After 1 second 0, after 3.5 seconds about 70 ms, after 4 seconds about 100 ms. For comparison, a sixteenth note at 120 beats a minute is 125 ms. Measured with several sounds at once, before the fix.](../images/overlap_drums_fall_behind.svg)

This told me where to look. [Clicks at the edges of a sound](04-clicks-at-the-edges.md) come when it starts or stops, but these jumps were in the middle of sounds that simply played on. And if [the mix were only too loud](31-many-sounds-one-output.md), it would distort but not slow down. So the audio output was probably running out of sound.

## What was going on

The *[codec](glossary.md#codec)* (the chip that turns numbers into sound) needs a new sample every 22.7 microseconds (millionths of a second), and it never waits. That's why there is a queue in between. The program fills it, and a part of the ESP32 called *DMA* carries the sound from the queue to the codec without the program's help. In my sampler the queue has eight [blocks](glossary.md#block), packets of 128 samples, about 23 ms of sound together.

If the program is late for a moment, the queue covers it. If it's too slow all the time, the queue runs empty. The output doesn't stop then, it plays what is still in its memory:

![The same wave twice, cut into blocks of 2.9 ms. With every block in time the wave is smooth. When block 5 is late, an old block plays in its place, the wave jumps at both of its edges, and block 5 and everything after it comes 2.9 ms later. Every late block adds another 2.9 ms, so the music falls behind. An illustration. The old block is the one from 8 blocks back, and the driver's auto_clear is off, as by default.](../images/late_block_plays_old_one.svg)

So why only with several sounds? Every sound that plays adds work, and a long one, like my drum loop, was also read from the SD card while it played. On top of that, the program called the *driver* (the ready-made code that runs the audio output) for each sample. Such a call has a job of its own: it checks that nobody else is using the output, finds the place in the queue, copies and lets go. My program paid for all of that to move one sample. The bars below are an example with made-up times, and only the limit is real:

![Bars of the time for one sample, with a limit of 22.7 microseconds, after which the audio chip needs the next one. One sound with a call for each sample: 8 for the sound and 6 for the call. Several sounds with a call for each sample: 19 and 6, over the limit. Several sounds with a call for each block: 19 and 0.05, below the limit. Only the limit is calculated, the other times are an assumed example.](../images/time_for_one_sample.svg)

The call takes the same time with one sound as with ten, so with one sound there can still be room for it.

How to find out how much time your program has, and how to get more of it, is in [A millisecond and a half to make the next sound](27-audio-deadline.md).

## What worked

The program still mixes sample by sample, but it puts the results aside. When it has 128 of them, it hands them over in one call.

![Two ways from the program to the queue. Before: one sample in each call, 44,100 calls a second. Now: 128 samples in one call, about 345 calls a second. Calculated for 44,100 samples a second. The samples are the same in both.](../images/one_call_for_a_block.svg)

I put it on the sampler, played the sounds together again and the breaks were gone. This was checked by ear, without counting late blocks.

That version also had new short fades at both ends of every sound. They can't be the cure, because a fade at the edge of a sound can't stop the drums from falling behind.

## Why this way

**Why 128.** The queue already worked in pieces of 128 samples, so one call now fills exactly one piece. A bigger block would save almost nothing more, because the call is already shared by 128 samples, and it would add delay.

**What it costs.** A sample can now wait until the block is full, up to 128 / 44,100 = 2.9 ms (calculated). That's about as long as sound needs to travel one meter, so it's like standing one step further from the speaker. It also takes about half a kilobyte of memory.

**What it doesn't fix.** The sounds need as much work as before, so at some number of them the time will run out again. Blocks only remove the waste.

## Check it on your bench

**Turn the mixer or the headphones down before you upload a program**, because the box may thump. Then bring the level up slowly, and leave some room, because several sounds together are louder than one.

1. Start one long sound, for example a drum loop, and add others one by one. If the stutter begins at a certain number of sounds, your program is probably running out of time. If one sound stutters already, look first at the screen and the card in step 4.
2. Find the place where your code, or the library you use, writes to the audio output. If it writes 4 bytes at a time, that is one sample for left and right, the same problem as I had. Then add only the counter of late blocks from [Going deeper](#going-deeper), test it as below and go to step 5. If it sends blocks already, add the counter and the timer.

   Print the numbers once a second and set the timer's result back to zero each time. Don't print from the part of the program that makes the sound, because printing takes time too.

   Test the counter before you trust it. Turn the mixer down and put `delay(100);` in the part that makes the sound. The number of late blocks has to jump. Then take the delay out again.
3. Play the same sounds again and compare. The limit for a block is its length divided by the [sample rate](glossary.md#sample-rate), so 128 / 44,100 = 2,902 microseconds:

   | Late blocks | Slowest block | What it means |
   |---|---|---|
   | don't grow | below the limit | The output gets its sound in time. If you still hear breaks, they are already in the mix or in the file. |
   | don't grow | sometimes above | The queue covers it, but there is little room left. |
   | grow with the number of sounds | above the limit | A block takes too long to make. Do step 4. If that changes nothing, [make the work itself faster](27-audio-deadline.md#what-i-tried). |
   | grow | below the limit | Something holds the program up between the blocks. Go to step 4. |

4. Take the other suspects away one at a time:
   - **The SD card.** Play the same sounds from memory instead of from the card. If the stutter stops, the program waits for the card. Blocks don't make that wait shorter. In my sampler the card now has [a reader of its own that works ahead](37-long-samples-from-a-slow-card.md). If you make the card faster, [test the new speed by reading](38-sd-card-that-lied.md), because a card can start without an error and fail later.
   - **The screen.** Switch the drawing off for a test. If the stutter stops, the screen takes time from the sound. Give the drawing to [the other core](29-two-cores.md) (the ESP32 has two processors in one chip), or [draw less](23-screen-without-flicker.md).
5. Send blocks instead, then repeat step 1 with the same sounds. If it still stutters, add the timer and go to step 3.

## Going deeper

**A block, a timer and a counter.** This is a short version for your own program, not the code from the sampler. It compiles for the ESP32 with Arduino-ESP32 3.3.9, but it was not run on a board.

```cpp
#include <Arduino.h>
#include <driver/i2s_std.h>

const int BLOCK = 128;               // the same as dma_frame_num
i2s_chan_handle_t output;            // your I2S output, 16 bit stereo
int16_t block[BLOCK * 2];            // left, right, left, right...
volatile uint32_t slowest = 0;       // microseconds
volatile uint32_t late = 0;          // late blocks

void playBlock() {                   // call it again and again
  uint32_t start = micros();
  for (int i = 0; i < BLOCK; i++) {
    int16_t s = nextSample();        // your function: all sounds, mixed
    block[2 * i] = block[2 * i + 1] = s;
  }
  uint32_t took = micros() - start;  // stop before the write, which waits
  if (took > slowest) slowest = took;

  size_t written = 0;
  i2s_channel_write(output, block, sizeof(block), &written, portMAX_DELAY);
}

bool IRAM_ATTR blockWasLate(i2s_chan_handle_t, i2s_event_data_t *, void *) {
  late = late + 1;
  return false;
}

void countLateBlocks() {             // before i2s_channel_enable()
  i2s_event_callbacks_t callbacks = {};
  callbacks.on_send_q_ovf = blockWasLate;
  if (i2s_channel_register_event_callback(output, &callbacks, nullptr) != ESP_OK)
    Serial.println("The counter is not working");
}
```

Call `countLateBlocks()` after `Serial.begin()`, so that you can see its message. The driver accepts the counter only while the output is off. If a library starts the output for you, switch it off with `i2s_channel_disable()`, call `countLateBlocks()` and switch it on again with `i2s_channel_enable()`.

The counter works with a program that writes one sample at a time too, so you can count before and after the change. It also grows when the program sends nothing at all, so send silence between the sounds, and don't count the moment after power-on.

**The library may do it for you, or not.** My sampler uses ESP8266Audio. In version 2.4.1 its I2S output makes one driver call for each sample on the ESP32. I kept the library and replaced only this step.

**A full queue.** The sampler doesn't wait when the queue is full. It keeps the block, does something else and tries again. The driver can also take only a part of a block, so the program remembers how many bytes have gone and sends the rest next time.

**An old block or silence.** The driver repeats old sound because its `auto_clear` setting is off by default. If you switch it on, a late block gives you silence instead. It's still a gap.

**Why my tests missed it.** The tests of the sampler ran on a computer, and their clock stopped whenever the output couldn't take more. In such a world nobody is ever late, and time is one of the things that [a test on a computer can't show](43-listen-before-you-flash.md) on its own. A new test lets the clock run on while the program works. With the example times from the diagram above, one call for each sample runs dry and blocks don't.

**Other work in each sample.** The mixer also looked through its list of up to 32 inputs for every sample of every sound. Now it looks once per round. When you search for wasted time, look for things that happen for each sample but could happen once for a block.

## Where this comes from

- Samplotron: [30bb6ba](https://github.com/jakubthedeveloper/Samplotron/commit/30bb6ba), the change to blocks, the fades and the new test
- Samplotron: [the recording and what it showed](https://github.com/jakubthedeveloper/Samplotron/blob/30bb6ba/docs/measurements/sample-test-2026-09-09.md), with the check on the device
- Samplotron: [`pcm_block_buffer.cpp`](https://github.com/jakubthedeveloper/Samplotron/blob/main/src/pcm_block_buffer.cpp), which collects the block, and [`audio_output_chain.cpp`](https://github.com/jakubthedeveloper/Samplotron/blob/main/src/audio_output_chain.cpp), which sends it and counts the late ones
- Samplotron: [audio regression tests](https://github.com/jakubthedeveloper/Samplotron/blob/main/docs/audio-regression.md), what the tests check and what they can't
- Samplotron: [bc5bf11](https://github.com/jakubthedeveloper/Samplotron/commit/bc5bf11), the counter and the shorter work in the mixer, and [71ef4d1](https://github.com/jakubthedeveloper/Samplotron/commit/71ef4d1), a reader of its own for the card

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If your sounds can play over each other now without breaking up, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/30-stuttering-when-sounds-overlap.md>
