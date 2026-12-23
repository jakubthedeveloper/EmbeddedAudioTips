# Long samples from a slow card: why do they start late or stutter?

> **In short:** A pad has to sound at once, but a memory card needs time to find a file and may be busy with another one. If the program waits for it, a long sound starts late, and several long sounds together can make everything stutter. My sampler now keeps the first 0.19 seconds of every long sound in memory and plays them right away. In that time a separate part of the program fetches the rest from the card and works ahead, so the music never waits for the card.

## What I heard

Samplotron is my sampler, built on an ESP32 (a small processor board). The sounds are WAV files on an SD card. Short ones are copied to memory when I switch the sampler on, and a long one was read from the card while it played.

With one long sound this worked. With several at once the music could stutter and sound stretched, also the drums that were in memory and didn't need the card at all.

There is another reason for [stuttering when sounds overlap](30-stuttering-when-sounds-overlap.md), and I had already repaired that one. This time the program was waiting for the card.

## What was going on

A long sound doesn't need much from a card. One second of it is 88,200 bytes, and even at its slowest setting my sampler reads about four times as much in a second (calculated).

The trouble was *when* it waited. The same part of the program mixed the sounds and read the card. Every 46 ms each long sound ran out and needed the next piece, which took about 11 ms at 4 MHz, and during that time nothing was mixed. The output has only 23 ms of sound in reserve.

![Two charts over 50 ms. Above each, the time when the program waits for the card, and below, how much sound still waits at the output. With one long sound the program waits 11 ms, and the 23 ms at the output go down to 12 and fill up again. With three long sounds started together it waits three times 11 ms, 33 ms in a row, so the output is empty for about 10 ms and all sounds stutter, also those in memory. Calculated for the slowest card clock of my sampler, 4 MHz, where one wait brings 4 KB, 46 ms of one sound. The output is full at first, and how fast it fills up again is assumed.](../images/stream_waits_in_a_row.svg)

Sounds that start on the same beat also run out at the same moment, so their waits come in a row. That is what you do in music all the time.

## What I changed

**A higher speed.** The sampler now asks the card for five times the speed, 20 MHz instead of 4. The waits get shorter, but the program still waits, and not every card with its wires can keep that speed. [A card can start correctly and still fail when it is read](38-sd-card-that-lied.md), so the sampler has to be ready to go down to 10 MHz, and then to 4.

**More sounds in memory.** Before, a sound longer than five seconds was always read from the card. Now the length doesn't matter, and whatever fits is copied to memory. A sound in memory doesn't need the card at all, but the memory ends at some point.

**A reader of its own.** The ESP32 has two processors in one chip, called [cores](glossary.md#core). One mixes the sounds (I call this part of the program the mixer, it's not the one on your table), and now the other one reads the card. Each long sound has a [buffer](glossary.md#buffer), a piece of memory with the next 186 ms of it. The reader keeps the buffers full, and the mixer only takes from them:

card -> reader -> buffer of each sound -> mixer -> output

The reader always goes to the emptiest buffer first, so no sound is forgotten while another one gets more than it needs.

**The start in memory.** With the reader the mixer doesn't wait anymore, but the start of a long sound still did. After a hit on a pad the reader had to finish what it was reading, find the file and bring the first piece, so at 4 MHz the sound could come up to 30 ms late. At 120 beats a minute, 30 ms is a quarter of a sixteenth note, enough to make a tight beat sloppy.

So the first 186 ms of each long sound now wait in memory too. The pad plays them at once, and the reader gets this time to catch up:

![Three rows over 300 ms after a hit on the pad. Everything from the card: up to 30 ms of silence, then the sound begins, so it is late. The start from memory: the sound begins at once, the first 186 ms are played from memory, and then it goes on with what the reader has brought. Meanwhile the reader finds the file and brings the first piece within 30 ms, has the next 186 ms ready after about 70 ms, and then only tops them up. The 70 ms are calculated for one long sound alone, at the slowest card clock of my sampler, 4 MHz. The wave is an illustration.](../images/stream_start_from_memory.svg)

You shouldn't hear the place where memory ends and the card takes over. The project's tests play the same sound with and without its start in memory, on a computer, and both come out the same to the last number. How many long sounds a real card can feed, a computer can't tell, so there is a [check for that](#check-it-on-your-bench) below.

## What if the card is still late?

A buffer can run dry when too many long sounds play or the card stops to think for too long. Then the mixer doesn't wait. It gives silence to that one sound and goes on with the others.

![Two panels with the same three sounds over six beats: a drum loop and a hi-hat loop from memory, and a long loop from the card. The card is late in the third beat. Before, everybody waited: all three sounds broke off, a short piece of old sound was repeated in the gap, and then everything was behind the beat. Now only the reader waits: the gap is silent and only in the long loop. The drum and the hi-hat stay on the beat, and the long loop goes on from where it stopped, so it is behind them. An illustration, with a gap much longer than in real life.](../images/stream_one_sound_stops.svg)

A hole in one sound is still a fault, and a loop that comes back late stays late until you start it again. But the beat goes on, and you can hear which sound has the problem.

## Why this way

**Why not everything from memory?** It would be the simplest way. The memory outside the ESP32, the [PSRAM](glossary.md#psram), is large, and my sampler can use 4 MB of it. After everything else at most 38 seconds are left for the sounds (calculated). One recording of a minute is already too long. If your sounds fit, copy them all and forget about the rest of this page.

**Which sounds go to memory?** The shortest ones first. This way as few sounds as possible depend on the card, and drums are usually among the short ones.

![An example with six sounds, calculated, in seconds of sound. The 4 MB of memory hold 47.6 seconds. The buffers of the reader take 3, 5.9 are kept free for the rest of the program, and 38.6 are left for the sounds. A kick of 0.5 seconds, a snare of 1, a voice of 6, a drum loop of 11 and a bass of 16 are in memory whole. An organ chord of 30 seconds doesn't fit in the 4 that are free, so only its first 0.19 seconds are there and the rest stays on the card. The shortest sounds go in first.](../images/stream_which_sounds_fit.svg)

**How long should the start be?** At least as long as the reader needs to bring the first piece, and then more, because several pads can be hit together and the reader finds the files one after another. My 186 ms cover the 30 ms of one sound six times. This costs 16 KB for each long sound, very little next to a whole recording, so there is no reason to save on it.

**What it costs.** The buffers take as much memory as three more seconds of sound, also when nothing plays from the card. Copying the sounds makes the sampler start more slowly: at 4 MHz a full memory takes almost 7 seconds even with a perfect card (calculated). And a sound that I try out from the library, or haven't saved to a pad yet, has no start in memory yet, so it can still come a bit late.

The PSRAM is slower than the memory inside the ESP32, but for a sound that is read in order it's fast enough. The reason is in [Which memory for the echo, which for the reverb?](28-memory-for-echo-and-reverb.md)

## Check it on your bench

**Turn your mixing desk or amplifier down before you change the program or the card**, and bring it up slowly. Switch the power off before you take the card out.

1. **Does the pad come late?** Load the same drum hit twice, once so that it plays from memory and once from the card. Let one key, or two notes at the same place in a sequencer, start both. Don't hit two pads by hand, because hands are not exact enough. If you hear two hits, or one that sounds hollow, the one from the card is late.
2. **Who waits for the card?** Play a steady beat from memory. Then start long sounds from the card, one more each time, and try to start them on the same beat.

   | What you hear | What it means |
   |---|---|
   | The beat stumbles too | The part that makes the sound probably waits for the card. Give the card a reader of its own, or first check the [other reasons for stuttering](30-stuttering-when-sounds-overlap.md#check-it-on-your-bench). |
   | The beat is steady, and a long sound has holes or sounds rough | The card can't bring enough, or the buffers are too short for its pauses. Do step 3. |
   | One long sound stops and doesn't come back | The card probably returned an error. [Test it by reading](38-sd-card-that-lied.md#check-it-on-your-bench). |
   | Everything is steady | Note how many long sounds you got to, and stay below that on stage. |

3. **How fast is your card?** The program in [Going deeper](#going-deeper) only reads from the card and plays nothing. It replaces the program on the board, so unplug headphones and speakers, load it, and put your own program back later. Set your pins, the card speed that your own program uses, and in `SOUNDS` how many long sounds you want to play at once. Copy a long WAV file to the card and open the serial monitor at 115200, the window that shows what the board sends over its [serial port](glossary.md#serial-port). If the upload doesn't work, unplug the board, take the card out, upload, unplug again and put the card back. The program prints a line like this one, with made-up numbers:

   ```text
   start 24.0 ms, round 66.0 ms of 93, card can feed 4.8 sounds
   ```

   - **start** is the longest wait after a hit. Multiply it by the number of long sounds that you want to start together. The start in memory has to be longer than that, and I would double it, because the reader may be busy with another sound.
   - **round** is the longest time in which every sound got a piece of 93 ms. It must stay well below 93. If it doesn't, try a higher card speed and [check that the card still reads correctly](38-sd-card-that-lied.md#check-it-on-your-bench), play fewer long sounds from the card, or copy more of them to memory.
   - **card can feed** is an average. Let the program run for a few minutes, because a card can be fast on average and still stop for a moment. That shows up in the other two numbers.

## Going deeper

**The test program.** It compiles for the ESP32 with Arduino-ESP32 3.3.9, but it was not run on a board. The pins are those of my sampler, a board with an ESP32-A1S. It counts with one channel, 16 bits and 44,100 numbers a second. For stereo write 176 in place of 88, and then a piece lasts 46 ms and not 93.

```cpp
#include <Arduino.h>
#include <SD.h>
#include <SPI.h>

const int SCK_PIN = 14, MISO_PIN = 2, MOSI_PIN = 15, CS_PIN = 13;  // your pins
const char *FILE_NAME = "/long.wav";    // 20 seconds or more
const uint32_t CARD_SPEED = 4000000;    // Hz, the library's normal speed
const int SOUNDS = 3;                   // how many play at once

const uint32_t BYTES_PER_MS = 88;       // one channel, 16 bits, 44,100 Hz
const uint32_t FIRST_PIECE = 2048, PIECE = 8192;

uint8_t piece[PIECE];
File sound[SOUNDS];
uint32_t part, worstStart = 0, worstRound = 0;

void stopHere(const char *why) {
  while (true) {
    Serial.println(why);
    delay(2000);
  }
}

void readOrStop(File &file, uint32_t bytes) {
  if (file.read(piece, bytes) != bytes) stopHere("The card stopped answering");
}

void setup() {
  Serial.begin(115200);
  delay(1000);
  SPI.begin(SCK_PIN, MISO_PIN, MOSI_PIN, CS_PIN);
  if (!SD.begin(CS_PIN, SPI, CARD_SPEED, "/sd", SOUNDS + 1)) stopHere("No card");
  for (File &file : sound) {
    file = SD.open(FILE_NAME);
    if (!file) stopHere("No such file");
  }
  part = sound[0].size() / SOUNDS;      // each sound gets its own part
  if (part < 20 * PIECE) stopHere("The file is too short");
}

void loop() {
  // A pad is hit: find the file and bring the first piece.
  uint32_t begin = micros();
  File hit = SD.open(FILE_NAME);
  if (!hit || !hit.seek(16384)) stopHere("Could not open the file");
  readOrStop(hit, FIRST_PIECE);
  worstStart = max(worstStart, (uint32_t)(micros() - begin));
  hit.close();

  // All sounds play on: one piece for each, 20 times.
  for (int i = 0; i < SOUNDS; i++) sound[i].seek(i * part);
  uint32_t all = micros();
  for (int n = 0; n < 20; n++) {
    begin = micros();
    for (File &file : sound) readOrStop(file, PIECE);
    worstRound = max(worstRound, (uint32_t)(micros() - begin));
  }
  all = micros() - all;

  float bytesPerMs = 20.0f * SOUNDS * PIECE * 1000 / all;
  Serial.printf("start %.1f ms, round %.1f ms of %lu, card can feed %.1f sounds\n",
                worstStart / 1000.0f, worstRound / 1000.0f,
                (unsigned long)(PIECE / BYTES_PER_MS), bytesPerMs / BYTES_PER_MS);
  delay(500);
}
```

**From milliseconds to bytes.** One channel with 16 bits at 44,100 a second is 88,200 bytes a second, so 1 ms is about 88 bytes. My start and each buffer have 16,384 bytes, 16,384 / 88,200 = 186 ms.

**How many long sounds at once?** This is what the wires allow, before the card needs any time for itself:

| Card clock | Bytes a second at most | Long sounds at most |
|---|---|---|
| 4 MHz | 500,000 | 5 |
| 10 MHz | 1,250,000 | 14 |
| 20 MHz | 2,500,000 | 28 |

A real card gives less. With 4 KB in 11 ms, 4 MHz is enough for four (calculated). My sampler has buffers for 16, and a sound that finds no free one doesn't start. The same sound hit again quickly needs two of them for a moment, because the old one is still fading out.

**Small pieces when it's urgent.** The reader takes 2 KB at a time while a buffer has less than 4 KB, so it can go to the next hungry sound soon. When there is more, it takes up to 8 KB, because each request to the card costs some extra time and big pieces need fewer of them.

**Loops.** At the end of a loop the reader goes straight on with the next round, and the file stays open. The start is played from memory again in every round, which gives the reader another 186 ms.

**Who gets the memory.** The starts of all sounds get their place first, and whole sounds take what is left.

**Two different counters.** The sampler counts late blocks at the output and moments when one sound ran dry, each on its own. The first number means that the mixer was late, the second that the card was. Without them, both are just "it stutters". It prints a line only in a second when something went wrong.

## Where this comes from

- Samplotron: [71ef4d1](https://github.com/jakubthedeveloper/Samplotron/commit/71ef4d1), the reader and the buffers, and [1af1273](https://github.com/jakubthedeveloper/Samplotron/commit/1af1273), the start in memory
- Samplotron: [887e23f](https://github.com/jakubthedeveloper/Samplotron/commit/887e23f), whole sounds in memory without a limit of length, and [bc5bf11](https://github.com/jakubthedeveloper/Samplotron/commit/bc5bf11), the higher speed and the first counters
- Samplotron: [`stream_manager.cpp`](https://github.com/jakubthedeveloper/Samplotron/blob/main/src/stream_manager.cpp), the reader, and [`audio.cpp`](https://github.com/jakubthedeveloper/Samplotron/blob/main/src/audio.cpp), which gives silence to a sound that ran dry
- Samplotron: [`sample_classifier.cpp`](https://github.com/jakubthedeveloper/Samplotron/blob/main/src/sample_classifier.cpp), which decides what goes to memory
- Samplotron: [the documentation](https://github.com/jakubthedeveloper/Samplotron/blob/main/docs/documentation.md), sections 4 and 6

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If your long sounds now start together with the drums, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/37-long-samples-from-a-slow-card.md>
