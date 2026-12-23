# How late is my echo?

> **In short:** Everything that goes through the processor of my echo box comes out 7.74 ms late (measured), mostly because the sound stands in a line and waits for its turn. The number first changed from one version of the program to the next, until I made the program join the line at a fixed moment. For an echo I left it as it is, because it's only as if the loudspeaker stood 2.7 m further away (calculated).

## The question

DubVoxBox is my echo and reverb box for voice and melodica, built on an [ESP32](glossary.md#esp32). My plan for it had this promise: the echo time you hear is the time you set.

But the sound needs some time to get through the box, even if the program does nothing with it. This is called *latency*, and because of it an echo set to 300 ms comes a bit later than that. To keep the promise, the program could make every echo shorter by exactly this time. For that I needed the number, and it had to be the same every time.

## How it was measured

The voice in my box is analog and goes straight to the output. Only the echo goes through the processor, so one recording of the output holds both, the voice on time and its copy late. The recorder has a delay of its own, but it's the same for both, so it drops out when you compare them. How the box, the mixer and the computer were connected is in [Letting AI hear the device](41-letting-ai-hear-the-device.md).

For the test, the program did only one thing: it held the sound back by exactly 250 ms. This kept the copy well apart from the voice. Everything above 250 was the delay of the box, and it was 6.29 ms, the same after a restart.

In the next version of the program the code for the start did the same as before, and only other parts changed. The delay was now 7.74 ms, the same on four starts in a row. So restarting the box was not enough to see the problem. It showed up only with a new *build*, which means a new version of the program loaded into the box.

## Where the milliseconds go

The program works on sound in small packets, called [blocks](glossary.md#block). The [codec](glossary.md#codec), the chip that turns sound into numbers and back, needs a steady stream, so finished blocks wait in line in a [buffer](glossary.md#buffer).

![The way of the sound through the box in two builds, drawn to scale. One build, 6.29 ms: a block of 64 samples fills up, 1.45 ms, then it stands in line for 3 times 1.45 ms, and the codec takes about 0.5 ms for in and out together. The next build with the same start code, 7.74 ms: each block waits one block more, another 1.45 ms. The totals were measured on the box, without the echo time itself. The blocks are calculated from the buffers, and the codec is the rest.](../images/late_echo_where_the_time_goes.svg)

The work of the program has no bar of its own. It's done while the block waits for its place, so a faster program would not bring the echo earlier. A shorter line or smaller blocks would, but then there is less time to [finish each block](27-audio-deadline.md).

## Why it changed with a new build

The two builds differ by 1.45 ms, which is exactly one block. The line is already moving when the program joins it, so the moment decides if all the blocks land one place earlier or one place later. That moment depended on how long the preparations at power-on took, and a change somewhere else in the program can make them longer or shorter.

![Two time drawings, not to scale. Before: the sound starts when the preparations at power-on are done, at any moment of a block. With the same start code, one build gave 6.29 ms and the next 7.74 ms. After: when the preparations are done, the program waits for a new block, then half a block more, fills the line with silence and starts there. Measured: 7.75, 7.73 and 7.73 ms on three starts, and 7.73 and 7.73 ms with longer preparations.](../images/late_echo_two_starts.svg)

Now the program waits for a new block, then half a block more, fills every free place with silence and starts there. As a test, the preparations were made longer by half a block, and the delay stayed the same.

It settled at the longer of the two times, and it stayed there on purpose, because a block that is finished late then has more room. That helped later, when [the cure for a hum made some blocks late](01-hum-from-my-own-code.md#why-this-way) and there were still no gaps. The finished box has the same buffers and the same start as the test program.

## Why I don't subtract it

Now the number was steady, and the program could make every echo 7.74 ms shorter. In the end I dropped this, and the promise too, because for an echo or a reverb it doesn't matter.

![Calculated for an echo set to 300 ms, drawn to scale. The voice is analog and comes on time, at 0. The repeats should come at 300, 600 and 900 ms and come at 307.74, 607.74 and 907.74, so close to the planned places that the lines almost touch. From one repeat to the next it's still 300 ms, as set. Below: in 7.74 ms sound travels 2.7 m in the air, so the echo is as late as if its loudspeaker stood 2.7 m further away. Without the slight tape wobble of my echo, and with sound at 343 m a second.](../images/late_echo_row_of_repeats.svg)

If you sing or play through the box, your own sound isn't late at all, because it stays analog. Only the echo is, and each repeat is made from the one before inside the program, so the 7.74 ms is added once and not every time. The rhythm of the repeats is the one you set.

You also set TIME by ear, with a knob. When the first repeat falls where you want it, the 7.74 ms is already in it.

There are cases where I would think again:

- **The voice goes through the processor too.** Then you hear yourself late, and there is nothing to subtract it from. If the analog voice plays at the same time, the two [mix badly](10-keep-the-voice-analog.md).
- **The echo follows a tempo in numbers**, such as a MIDI clock. Then subtracting is easy: ask for 292.26 ms to get 300.
- **The effect needs very short delays.** Nothing can come out earlier than the box allows.

## Check it on your bench

My box could be measured with one recording, because its voice is analog. The way below works for any box that can pass a sound through.

You need a recorder or an audio interface with two inputs, and a player with a headphone socket, such as a laptop. The cable between them has one stereo plug for the player and two mono plugs, one for the left side and one for the right.

![Two tests side by side. First without the box: the headphone socket of a player sends the same click left and right, over a cable with one stereo plug and two mono plugs, straight to inputs 1 and 2 of a recorder. Both clicks start at the same moment, so the difference is 0 and the test works. Then with the box: left still goes straight to input 1, and right goes through the box, from its line output, to input 2. The click on track 2 starts later, and the distance from start to start is the delay of the box. Turn everything down before you connect or change a cable, then bring it up slowly. An illustration, not a real recording.](../images/late_echo_two_track_test.svg)

1. Make a click that is the same on the left and on the right. In Audacity, Generate -> Rhythm Track at 60 beats a minute gives one tick a second. Switch off all effects on the player and on the recorder.
2. **Turn everything down before you connect or change a cable**, and don't wear headphones, because a click can be loud. **Switch off monitoring**, which plays the inputs back through the output. Otherwise the sound can go round through the box and get very loud. Switch off phantom power (48 V for microphones) on both inputs too.
3. Connect left to input 1 and right to input 2, without the box. Start the clicks, bring the volume up slowly and record a few. Zoom in and compare the two tracks. The clicks should start together. If they don't, write down the difference and subtract it later.
4. Let the program pass the sound straight through, without any effect. [Going deeper](#going-deeper) has a short one for the ESP32. Leave out its line with `startInStep` for now, because that is the cure and you first want to see the problem. If your box has an analog voice too, switch it off. Turn the volume down and put the box between the right side and input 2. **Use the line or headphone output of the box, never a [loudspeaker output](08-speaker-terminals-are-not-a-line-output.md).** Bring the volume up slowly, because a microphone input needs very little, and record again.
5. Select from the start of a click on track 1 to the start of the same click on track 2, and read the length. If you get [samples](glossary.md#sample), divide them by the sample rate: 372 at 48,000 a second are 7.75 ms. Use the start and not the peak, because the box can change the shape of the click or turn it upside down.
6. Switch the box off and on and measure again, three times. Then make the preparations at power-on longer by a part of a block and measure once more. In an Arduino program for the ESP32, this line goes in after the audio is switched on and right before the sound starts. Try a few different numbers, all shorter than your block:

   ```cpp
   delayMicroseconds(700);   // only for the test
   ```

   A jump in the result proves that the start matters. No jump doesn't prove the opposite, because you may not have hit the right moment.
7. Put `startInStep` back and repeat step 6. The delay should now stay the same.

The delay of the player and of the recorder is in both tracks, so it drops out. Step 3 is there to prove it.

Now calculate what you should get. Multiply the number of buffers by their length and divide by the sample rate. In my box that is 4 x 64 / 44,100 = 5.8 ms. Add about half a millisecond for the codec (what was left in mine, with the ES8388), and up to one block more.

| You get | What it means |
|---|---|
| about what you calculated, the same every time | This is the number of your box. |
| a jump by one whole block | The delay depends on when your program starts. `startInStep` below starts at a fixed moment. |
| a lot more | The sound waits somewhere else too, in a second buffer or in an effect that is still on. |

By calculation, the first repeat of an echo comes later than the distance between two repeats by exactly this delay, if the repeats are made inside the program.

## Going deeper

**The start.** This is a short version of the one in my box. The original was measured on the box. This version compiles for the ESP32 with Arduino-ESP32 3.3.9, but it was not run on a board. `input` and `output` are the two sides of the I2S (the connection to the codec), already switched on.

```cpp
#include <Arduino.h>
#include <driver/i2s_std.h>
#include <esp_rom_sys.h>

const int BLOCK = 64;                 // the same as dma_frame_num
const int SAMPLE_RATE = 44100;

// Call it in the part that makes the sound, right before its endless loop.
void startInStep(i2s_chan_handle_t input, i2s_chan_handle_t output) {
  int16_t block[BLOCK * 2];           // 16 bit stereo: left, right, left...
  const int16_t silence[BLOCK * 2] = {};
  size_t bytes = 0;

  // 1. Throw away the old input, at most 16 blocks.
  for (int i = 0; i < 16; i++)
    if (i2s_channel_read(input, block, sizeof(block), &bytes, 0) != ESP_OK) break;

  // 2. Wait for one new block.
  i2s_channel_read(input, block, sizeof(block), &bytes, 100);

  // 3. Wait half a block, to be far from this moment and from the next one.
  esp_rom_delay_us(BLOCK * 1000000 / SAMPLE_RATE / 2);

  // 4. Fill every free place in the line with silence.
  while (i2s_channel_write(output, silence, sizeof(silence), &bytes, 0) == ESP_OK) {}
}

// For the test on the bench: the sound goes in and straight out.
void passSoundThrough(i2s_chan_handle_t input, i2s_chan_handle_t output) {
  int16_t block[BLOCK * 2];
  size_t bytes = 0;
  startInStep(input, output);         // the cure: leave it out for the first test
  while (true) {
    i2s_channel_read(input, block, sizeof(block), &bytes, portMAX_DELAY);
    i2s_channel_write(output, block, sizeof(block), &bytes, portMAX_DELAY);
  }
}
```

One block must be exactly as long as one buffer of the driver (`dma_frame_num`), and nothing slow may stand between this start and the loop. The `0` at the end of a read or a write means "don't wait".

**The old start.** It threw away the old input too, but after each block it wrote one block of silence, until no input was left. That fills the line as well, but it can end at any moment, and this moment decided about the 1.45 ms.

**The numbers.** The first row is another test program, with large buffers. The buffers decide almost everything, and the codec's part stays about the same.

| Buffers | Sound in them (calculated) | Delay (measured) | Left for the codec |
|---|---|---|---|
| 8 x 256 samples | 46.44 ms | 46.9 ms | about 0.46 ms |
| 4 x 64 samples | 5.80 ms | 6.29 ms | about 0.48 ms |
| 4 x 64 samples and one block of waiting | 7.26 ms | 7.74 ms | about 0.48 ms |

**A sweep instead of a click.** In my box the test sound was a tone that slides from 20 Hz to 20 kHz in six seconds. A program then calculates where a click would have come out. It takes more work than a click, but the same recording also shows how loud the echo path is at each frequency.

## Where this comes from

All in the public [DubVoxBox](https://github.com/jakubthedeveloper/DubVoxBox) repository:

- [Device notes](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/device/stage-2.md), section D4, with the measured delays
- [Platform facts](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/platform/FACTS.md), the rows about I2S: how the line works and the two builds
- [`audio_port.cpp`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/lib/fx_device_drivers/src/audio_port.cpp), the start (`drain`), and [0d68c78](https://github.com/jakubthedeveloper/DubVoxBox/commit/0d68c78), the change from the old one
- [Testing on the hardware](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/hardware-testing.md), the setup, and [`codec_check.py`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tools/codec_check.py), the measurement
- [DEVICE_PLAN.md](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/DEVICE_PLAN.md), D5, the decision not to subtract it

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If you know now how late your box is, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/35-how-late-is-my-echo.md>
