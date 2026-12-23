# Can reading the knobs make gaps in the sound?

> **In short:** Yes, if the program stops making the sound while it waits for the knobs. The ESP32 has two processors in one chip, called *cores*. In my echo box one core only makes the sound, and the other reads the knobs and leaves their positions where the first one can take them without waiting. If your program has time to spare, one core can do both, as in my drum synth.

## The question

DubVoxBox is my echo and reverb box, and RudeBox is my drum synth. Both have an ESP32 inside and both read their knobs through the same kind of chip, a *converter* that turns the position of a knob into a number.

RudeBox does everything in turn on one core: it makes a bit of sound, reads the knobs, makes the next bit. That is the simplest way. So why didn't I do the same in the echo box?

## What was going on

The program makes the sound in small packets, called [blocks](glossary.md#block). The [codec](glossary.md#codec), the chip that turns them into a signal for the mixer, plays one after another and never waits. If the next block isn't ready, these two boxes play silence in its place. [A millisecond and a half to make the next sound](27-audio-deadline.md) is about this deadline.

In DubVoxBox a block lasts 1.45 ms. One gap of that length would be a click, and if the gaps kept coming back, I would expect a rattle or a buzz on top of the echo.

The knobs are slow compared to that. The processor asks the converter about each knob and waits for the answer, and all eight together take about 3 ms (measured in the box). I read them every 10 ms, so that alone is 30 % of the time. The slowest blocks of the echo and the reverb usually need 92 % of their time (measured). Together that makes 122 % (calculated). A few blocks that wait ready can cover for a late one, but not for a core that always has too much to do.

![Bars of the work that has to fit into 10 ms, the time from one reading of the knobs to the next. On one core the knobs take 3 ms and the sound 9.2 ms, together 12.2 ms. That is 2.2 ms too much in every round, so gaps in the sound keep coming back. On two cores, core 1 makes the sound in 9.2 ms, and core 0 reads the knobs in 3 ms at the same time and then rests until the next reading, so both fit. Calculated from times measured in DubVoxBox. The sound is made in small blocks, drawn as one bar. The slow blocks usually need 92 % of their time, and the bar counts with them.](../images/knobs_in_the_way_of_sound.svg)

So in DubVoxBox one core makes the sound and never talks to the converter. The other one reads the knobs every 10 ms. If the converter is slow or doesn't answer, only the knobs suffer, and after a failed reading [the box keeps their last positions](22-knobs-on-their-own-bus.md#separate-wires-are-only-half-of-it).

## How do the positions get to the other core?

With two cores there is a new problem. Both work at the same moment, so the sound can ask for the knobs while the other core is still writing them down.

![What the audio core gets at a moment when the knob core has written the new SEND and TIME, but not FEEDBACK and LEVEL. With one shared set it gets SEND and TIME new, FEEDBACK and LEVEL old. With one set and a lock it gets nothing yet and waits until the writing is done. With three cards, my way, it gets the last finished set at once, all four old. The new set comes complete with a later block. An illustration with four knobs.](../images/shared_set_lock_or_cards.svg)

The usual protection is a *lock*, which works like a key to a room: while one core is inside, the other stands at the door. But then the sound waits for the knobs again, and that is what I wanted to avoid.

DubVoxBox has three places for a set of knob positions instead. Think of three cards. Each core holds one, and the third lies on a table between them.

![Four steps with cards A, B and C. 1: the knob core writes set 5 on its card A, and nobody else can see it yet. B with the old set 3 lies on the table, and the audio core plays set 4 from card C. 2: the knob core swaps in one step. Card A goes to the table, marked NEW, and B comes back. 3: set 6 is ready before anybody has taken set 5. The knob core writes it on card B and swaps again, so set 5 comes back and is never played. 4: the next block starts. The audio core sees NEW, swaps C for B and plays the whole set 6. If nothing is new, the audio core keeps its card and plays the same set again. It never waits. An example: in DubVoxBox step 3 is rare, because a new set comes every 10 ms and a block every 1.45 ms.](../images/three_cards_and_a_table.svg)

Nobody ever writes on a card that the other core is reading, because each card is in one place only. The swap is a single step for the processor, so there is no moment when it is half done. That's why the sound always gets a complete set, and it uses the same one for the whole block.

A set that nobody took is lost, and for knobs this is right: only the last position matters. Notes are different, because each one has to be played. My sampler puts them in a *queue*, a line where they wait for their turn.

### Does it work?

The project's tests run this code on a computer, where one side writes at least a million sets as fast as it can and the other keeps reading. The reader never got a mixed set, or one older than the set before.

On the box itself the program counts the lost pieces of sound. I turned TIME from end to end for five minutes. It counted none, and I heard none.

## When is one core enough?

It depends on how long a block lasts and how much of that time the sound needs.

![Bars of time. In RudeBox, a drum synth, one block lasts 5.8 ms and the knobs take about 3 ms. It fits, and about 2.8 ms are left to make the sound. In DubVoxBox, an echo and reverb, one block lasts 1.45 ms and the knobs take about 3 ms. It doesn't fit: one reading takes as long as two blocks. The 3 ms were measured in DubVoxBox. RudeBox has the same converter chip at the same speed, but there I calculate with this number.](../images/does_the_reading_fit.svg)

For one drum voice this is enough, so RudeBox stays with one core. Nothing happens at the same moment there, so it doesn't need the three cards either, and the program is shorter and easier to understand. For a simple instrument it's a good place to start.

The price is that everything waits for the knobs:

- About half of each block goes to waiting, so there is less room for a second voice or an effect.
- If a wire to the converter gets stuck, one question can take up to 50 ms, the normal limit in the Arduino library, and all eight up to 0.4 seconds (calculated). RudeBox has only about 23 ms of sound in its [buffers](glossary.md#buffer), so the sound would break up until the wire is free, and hits on the pad could get lost.

If you are just short of time, there is a step in between: read one knob after each block instead of all eight. In DubVoxBox one knob takes about 0.4 ms (calculated), which is still more than the echo leaves free.

Two cores have a price too. Every value that goes from one to the other needs a safe way, and mistakes there are hard to find, because they show up only when both cores meet at the wrong moment.

## Check it on your bench

This test shows if your sound waits for the knobs. Turn the mixer down before you load each version, bring it up only a little, and don't wear headphones, because a broken sound can be loud.

1. Play the longest and smoothest sound you have, such as a low steady tone. Gaps are easy to hear in it.
2. Find the function that asks the converter and add a long wait inside it, just before the first question. If your program uses a lock while it reads, the wait must be inside the lock:

   ```cpp
   delay(100);   // only for the test
   ```

3. Load it and play the same sound. If the sound goes on as before and only the knobs react late, it doesn't wait for them. If you hear about ten gaps a second, a stutter, a rough buzz or mostly silence, it does. A buzz or a stutter probably means that your program [repeats old sound instead of playing silence](30-stuttering-when-sounds-overlap.md).
4. Take the wait out. If the sound did wait, that doesn't have to be a fault. Step 5 shows if there is enough time.
5. Measure the longest reading:

   ```cpp
   uint32_t longest = 0;                      // global, above setup()

   uint32_t start = micros();
   readKnobs(knobs);                          // your own function
   uint32_t spent = micros() - start;         // in millionths of a second
   if (spent > longest) longest = spent;      // print it once a second
   ```

   A complete program that measures and prints is in [A millisecond and a half to make the next sound](27-audio-deadline.md#check-it-on-your-bench).

   Measure the code that makes one block in the same way, but without the calls that send and receive the sound, because they wait on purpose. A block lasts its number of samples divided by the [sample rate](glossary.md#sample-rate): 256 / 44,100 = 5.8 ms. If both times together come close to that, use the second core or read one knob at a time.
6. Take the printing out again, because it can make gaps by itself.

If the test is fine but the sound is still not clean, listen to when it happens:

| What you hear | What it probably is |
|---|---|
| Gaps, also when the program doesn't read the knobs at all | The sound itself takes too long, or something else holds it up, such as printing or [a memory card](37-long-samples-from-a-slow-card.md). |
| A crackle only while you turn a knob | The value jumps in steps, see [Turning a knob without a zipper noise](32-knob-without-zipper-noise.md). Or the turning gives the sound more work. Measure the block again while you turn. |
| A steady tone with nobody touching anything | First check that it isn't [hum from the mains](02-what-is-that-hum.md). If it isn't, a job that repeats may get into the sound through the supply. The second core doesn't help with that, see [The hum that was my own code](01-hum-from-my-own-code.md). |

## Going deeper

**The three cards in code.** This is a shorter version of the one in DubVoxBox. It was compiled for the ESP32 with Arduino and the handover was tested on a computer with two threads, but it was not run on a board:

```cpp
#include <atomic>

struct Knobs { float level = 0, time = 0, tone = 0; };

class KnobInbox {
 public:
  void post(const Knobs& knobs) {        // only the core with the knobs
    cards[writing] = knobs;
    writing = table.exchange(writing | NEW, std::memory_order_acq_rel) & 3;
  }
  Knobs latest() {                       // only the core with the sound
    if (table.load(std::memory_order_acquire) & NEW)
      playing = table.exchange(playing, std::memory_order_acq_rel) & 3;
    return cards[playing];
  }
 private:
  static constexpr uint32_t NEW = 4;
  Knobs cards[3];                        // three cards: 0, 1 and 2
  uint32_t writing = 0;                  // the knob core's card
  std::atomic<uint32_t> table{1};        // the card on the table, + NEW
  uint32_t playing = 2;                  // the audio core's card
};
```

**Reading on the other core.** Arduino runs `loop()` on core 1. If your sound is made there, the knobs go to core 0. If your sound has a task of its own, check which core it runs on. `readKnobs()` is your own function, which returns `false` when the converter doesn't answer:

```cpp
KnobInbox inbox;                         // global, not made with new

void knobTask(void*) {
  Wire.begin(23, 18, 400000);            // my pins for SDA and SCL, then the speed
  TickType_t wake = xTaskGetTickCount();
  for (;;) {
    Knobs knobs;
    if (readKnobs(knobs)) inbox.post(knobs);
    vTaskDelayUntil(&wake, pdMS_TO_TICKS(10));
  }
}

// in setup():
xTaskCreatePinnedToCore(knobTask, "knobs", 4096, nullptr, 5, nullptr, 0);

// before each block of sound:
const Knobs knobs = inbox.latest();      // use this copy for the whole block
```

Four things here are easy to get wrong:

- **One writer and one reader.** If a second task, such as MIDI, also calls `post()`, two of them can write on the same card. Let one task collect everything and post it.
- **Both swaps need `memory_order_acq_rel`.** A card goes around and gets written again. This order makes sure that one core has finished with a card before the other touches it. With a weaker one the program can pass every test and still be wrong.
- **Keep the inbox in the internal memory.** A global object is there. In the external memory ([PSRAM](glossary.md#psram)) the swap on the ESP32 uses a lock, so one core can wait for the other after all.
- **Start the wires inside the task.** `Wire.begin()` puts its interrupt, the signal that a byte has arrived, on the core that calls it. If you call it in `setup()`, it interrupts core 1, usually the one with the sound.

Until the first `post()` the sound gets the starting values from `Knobs`, so choose ones that are safe. In DubVoxBox all knobs start at zero, and the effect is silent.

**One knob alone is simpler.** The three cards keep a set together. If your values don't depend on each other, one `std::atomic<float>` for each is enough:

```cpp
std::atomic<float> toneKnob{0.5f};                     // global

toneKnob.store(value, std::memory_order_relaxed);      // the core with the knobs
float now = toneKnob.load(std::memory_order_relaxed);  // the core with the sound
```

Read it once at the start of the block. A plain `float` may seem to work too, but the language doesn't promise it when two cores use it at once.

**Why not another way without a lock?** One of them (a *seqlock*) lets the reader check if the set changed while it was reading, and read again if it did. The writer never waits, but the reader may have to try several times. Here the reader is the sound, so I needed it the other way around.

**The way back.** The clip light goes from the sound to the knob core, and it's only a yes or no, so [one note is enough for it](15-clip-light-comparator-or-code.md#going-deeper).

**An ESP32 with one core**, such as the C3, can do this too. The usual way is a separate task for the sound with a higher priority, which interrupts the task with the knobs. The handover stays the same.

## Where this comes from

- DubVoxBox: [`panel_inbox.h`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/lib/fx_core/src/controls/panel_inbox.h) and [`panel_inbox.cpp`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/lib/fx_core/src/controls/panel_inbox.cpp), the three cards, and [the test with two threads](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/test/test_controls/test_panel_inbox_threads.cpp)
- DubVoxBox: [the task: the handover between the cores](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tasks/T11b-panel-inbox.md), with the ways that were rejected
- DubVoxBox: [`control_task.cpp`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/lib/fx_device_drivers/src/control_task.cpp), the core with the knobs, and [`box_stage.cpp`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/lib/fx_device/src/device/box_stage.cpp), the core with the sound
- DubVoxBox: [measurements on the device](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/device/stage-2.md), [the five minutes with TIME](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/tasks/D09-steady-cpu-load.md) and [platform facts](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/platform/FACTS.md), the swap in the two memories
- RudeBox: [`application.cpp`](https://github.com/jakubthedeveloper/RudeBox/blob/main/src/application.cpp), sound and knobs in turn, [`synth_control_input.cpp`](https://github.com/jakubthedeveloper/RudeBox/blob/main/src/synth_control_input.cpp), the reading, and [`audio_io.cpp`](https://github.com/jakubthedeveloper/RudeBox/blob/main/src/audio_io.cpp), the buffers
- Samplotron: [`trigger_engine.cpp`](https://github.com/jakubthedeveloper/Samplotron/blob/main/src/trigger_engine.cpp), the queue for the notes
- Arduino core for ESP32: [`Wire.cpp`](https://github.com/espressif/arduino-esp32/blob/master/libraries/Wire/src/Wire.cpp), the limit of 50 ms

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If your knobs no longer get in the way of your sound, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/29-two-cores.md>
