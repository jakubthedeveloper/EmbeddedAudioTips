# The SD card that worked, but lied: why is my list of sounds empty?

> **In short:** An SD card can start without an error at a high speed and then fail when the real reading begins. My sampler could then come up with an empty library, as if there were no files on the card. Now it reads the first 64 KB of the card twice before it trusts a speed. If a read fails or the two copies differ, it goes down from 20 to 10 and then to 4 MHz.

## What went wrong

Samplotron is my sampler, built on an [ESP32](glossary.md#esp32) (a small processor board). Its sounds are [WAV files](glossary.md#wav-file) on an SD card. The preset, a file that says which key plays which sound, is there too.

At 4 MHz, the usual speed of the library that reads the card, the sampler could stutter with several long sounds at once, so the speed went up to 20 MHz. [Long samples from a slow card](37-long-samples-from-a-slow-card.md) tells the rest of that story.

At 20 MHz the card could still start, and the log (the messages that the program sends over USB, through its [serial port](glossary.md#serial-port)) said that all was well. But then the sampler could come up with an empty library and no preset, so no key had a sound. Nothing said that reading had failed.

## What was going on

"The card started" means less than it seems. The library says hello to the card at 0.4 MHz, 50 times slower than the speed I asked for. Only then it switches to 20 MHz, and at that speed it reads about three blocks of 512 bytes to find out where the files are. If these arrive, it reports success.

The real work is thousands of blocks. If a bad one comes only now and then, the start has almost no chance to meet it:

![Bars that show how often no bad block turns up, in two groups. When 1 block in 1,000 is bad: 99.7% for the start of the card, which reads 3 blocks, 77% for my check with 256 blocks, and below 1% for 30 seconds of mono sound with 5,168 blocks. When 1 block in 100 is bad: 97% for the start, 8% for my check and 0% for the sound. The more blocks you read, the sooner you meet a bad one. Calculated, as if every block failed by chance on its own. Real faults often come in groups. A block is 512 bytes, and a bad one still can't be read after the library has tried again.](../images/card_start_or_real_work.svg)

The speed matters because every bit gets its own short time on the wire. At 4 MHz that is 250 nanoseconds (billionths of a second), at 20 MHz only 50. If the voltage hasn't settled by then, the ESP32 can read a 0 as a 1. In my sampler the cause was probably the connection between the card and the ESP32.

### Why it looked like an empty card

The program asks for the next file again and again until there are no more. When a read fails, it gets the same answer, "no more files", and stops there. So a fault looks like a short list or an empty one. This is what you would notice, going by the code of the sampler:

| What can't be read | What you notice |
|---|---|
| The list of files | The library is empty, or it ends too early and can be different after the next power-on. |
| The preset | The sounds are in the library, but the keys are silent. |
| The start of a WAV file | The sound is marked with `!` and `READ ERROR`, and it doesn't play. |
| The rest of a long sound, while it plays | The sound stops in the middle. |

**If your preset is gone after power-on, don't save.** Switch the box off first and look at the card on a computer. My sampler keeps only one backup of the preset, so a second save would delete the good one. What to do with the files then is in [The bug that hides when you plug in USB](40-bug-that-hides-on-usb.md#why-this-way).

### Can a wrong number get into the sound?

The fault in my sampler was a read that failed, not a wrong number. Whether a wrong number can get through depends on the library. The card can send a *checksum* with every block, a number calculated from its content. If the block and the checksum don't fit together, the library knows that something went wrong on the way.

![What arrives from the card when a block is bad: the same 23 milliseconds of a tone three times, cut into four blocks of 5.8 milliseconds. First, the file on the card, a smooth wave. Second, without a checksum: one bit in block 3 is wrong and nobody notices, so the wave has a tall spike, which you hear as a click. Third, with a checksum: block 3 is still bad after three tries, so it is refused, and block 4 is not read. My sampler then stops the sound at once, up to 0.4 seconds before the bad block, because it reads ahead. An example, calculated.](../images/card_refused_or_wrong.svg)

The SD library for the ESP32 with Arduino uses the checksum. It tries a bad block up to three times and then refuses it, so in my sampler a bad card should mean missing sounds and not noise. SdFat, another common library, leaves the checksum off unless you switch it on. There a wrong number can go straight to the speaker.

## What I tried

The first version with 20 MHz already had a way back: if the card didn't start, the program tried 10 MHz and then 4. That was no help here, because the card did start. The program has to test the reading, not the start.

## What I changed

![Three columns, 20, 10 and 4 MHz. In each one the program starts the card, reads its first 64 KB twice and compares. If both copies are the same, the check is passed and the sampler uses this speed. If the card doesn't start, a read fails or the copies differ, it goes to the next lower speed. At 4 MHz it uses the card whether the check is passed or not, and a failed check goes in the log. If the card doesn't start at 4 MHz either, the library stays empty. From the program of my sampler.](../images/card_three_speeds.svg)

The log now also says which speed was refused and why: a read failed, or both worked and gave different data. It also prints the number of WAV files it found. If it says 0 and you know there are 20 on the card, you know where to look.

## What the check can't find

- **The same mistake twice.** Two equal copies can both be wrong.
- **A rare fault.** The chart above shows it: with one bad block in 1,000 the check still passes three times out of four.
- **A fault in the sounds themselves.** The check reads only the first 64 KB of the card, and on a FAT32 card no sound is stored there (calculated).
- **A fault that comes later**, for example when a contact moves while you play. The check runs only at power-on.
- **A fault in writing.** It only reads.

So a passed check means "not clearly broken". To know more, read the real files, as the program below does.

## Why this way

**Why not stay at 4 MHz.** It's the safe choice if your sounds are short or fit in memory. For long sounds that play from the card, a higher speed leaves more room.

**Why it plays on when 4 MHz fails too.** The sampler worked at 4 MHz before there was any check. If something is wrong with the check itself, it shouldn't make the box silent.

**What it costs.** The two copies take at least 0.05 seconds at 20 MHz and 0.26 at 4 MHz (calculated), once at power-on.

## Check it on your bench

The [test program](#the-test-program) reads every file in one folder twice at each speed and prints a checksum of all of them. **It only reads. It never writes to the card and never formats it.** Copy the card to your computer first anyway, because a card with read errors may be at its end. Don't use the example `SD_Test` from the library for this, because it writes and deletes files.

1. Turn the mixer down and take the headphones off, because the box may thump when you upload a program.
2. Write the pins of your card slot and the name of your folder into the program. The pins in it are for the ESP32 Audio Kit.
3. Switch the box off, put the card in and connect only the USB cable. Open the serial monitor at 115200 and upload the program. If the upload doesn't work, unplug, take the card out, upload, unplug, put the card back and plug in again. On some boards the card shares a pin that has to be low for the upload.
4. Wait for `done`. This takes time: 100 MB of sounds need more than 10 minutes (calculated), and the monitor can be quiet for more than three minutes in between. For a first try use a folder with a few files. Then compare the number of files, the read errors and the checksum in all six rounds.
5. Compare the files with those on your computer. The first round prints a checksum for each file, and [one command](#the-checksums-on-the-computer) prints the same for the originals.

![A table with four results of the test. The files are read twice at 4, 10 and 20 MHz, and the last column is the original on the computer. The same letter means the same checksum. 1, all the same: 20 MHz is fine for these files. 2, only 20 MHz differs: it is too fast here, use 10. 3, the two rounds differ also at 4 MHz: slower is not enough, check the wires, the slot and the card. 4, all the same on the card, but different on the computer: the file on the card is different, copy it again. A read error or a missing file counts as a different letter. On the computer, compare file by file with the list from the first round. Follows from how the program works, not measured.](../images/card_bench_readings.svg)

If a speed fails, change one thing at a time and run the test again:

- **Another card** with the same files. If the fault goes away, it was the card.
- **The cable.** Espressif, the maker of the ESP32, warns that adapters on loose wires are often unreliable and may need a lower speed. Make the wires shorter, or solder them. On the Audio Kit the slot is on the board, so there's no cable to change.
- **The [pull-ups](glossary.md#pull-up)**, resistors that hold a wire high when nobody speaks. Espressif asks for 10 k on the command line and all four data lines of the card, also those that your program doesn't use. Look in the drawing of your board or adapter to see if they are there. Don't add one to a line that goes to GPIO12 or GPIO2 before you read [what these pins do at power-on](26-pin-already-taken.md#pins-to-check-first-on-a-classic-esp32). A pull-up on GPIO12 can stop the board from starting, and one on GPIO2 can block the upload.
- **A lower speed**, if nothing else helps.

At the end load your own program again, bring the mixer up slowly and play your longest sound to its end.

If you have a Samplotron, look at its log first. `SD: mounted at 20000000 Hz` means that the check passed at full speed, and `rejected` stands next to every speed that failed.

## Going deeper

### The test program

It compiles for the ESP32 with Arduino-ESP32 3.3.9 and was tried on a computer with a simulated card, a good one and a bad one. It was not run on a board.

```cpp
#include <Arduino.h>
#include <SD.h>
#include <SPI.h>

const int CARD_CS = 13, CARD_MISO = 2, CARD_MOSI = 15, CARD_SCK = 14;
const char *FOLDER = "/samples";
const uint32_t SPEEDS[] = {4000000, 10000000, 20000000};

uint32_t checksum(uint32_t sum, const uint8_t *data, size_t count) {
  sum = ~sum;                          // CRC-32, the same as in a zip file
  while (count--) {
    sum ^= *data++;
    for (int bit = 0; bit < 8; bit++)
      sum = (sum & 1) ? (sum >> 1) ^ 0xEDB88320 : sum >> 1;
  }
  return ~sum;
}

void readFolder(bool showFiles) {      // opens files only for reading
  static uint8_t data[4096];
  uint32_t files = 0, errors = 0, bytes = 0, all = 0;
  File folder = SD.open(FOLDER);
  if (!folder || !folder.isDirectory()) {
    Serial.println("can't open the folder");
    return;
  }
  while (File file = folder.openNextFile()) {
    if (file.isDirectory()) continue;
    uint32_t sum = 0, left = file.size();
    bytes += left;
    while (left > 0) {
      size_t got = file.read(data, min<size_t>(left, sizeof(data)));
      if (got == 0 || got > sizeof(data)) break;
      sum = checksum(sum, data, got);
      left -= got;
    }
    files++;
    if (left > 0) errors++;
    all = checksum(all, (uint8_t *)&sum, sizeof(sum));
    if (showFiles) Serial.printf("%08lX %s%s\n", (unsigned long)sum,
                                 file.name(), left > 0 ? " READ ERROR" : "");
  }
  Serial.printf("%lu files, %lu bytes, %lu read errors, checksum %08lX\n",
                (unsigned long)files, (unsigned long)bytes,
                (unsigned long)errors, (unsigned long)all);
}

void setup() {
  Serial.begin(115200);
  delay(1000);
  SPI.begin(CARD_SCK, CARD_MISO, CARD_MOSI, CARD_CS);
  for (uint32_t speed : SPEEDS) {
    for (int round = 1; round <= 2; round++) {
      Serial.printf("%lu MHz, round %d: ", (unsigned long)speed / 1000000, round);
      if (SD.begin(CARD_CS, SPI, speed)) {   // never add "true" here
        bool first = (speed == SPEEDS[0] && round == 1);
        if (first) Serial.println();
        readFolder(first);
      } else {
        Serial.println("the card doesn't start");
      }
      SD.end();
    }
  }
  Serial.println("done");
}

void loop() {}
```

**Leave `SD.begin()` as it is.** It has one more setting, `format_if_empty`, which is off by default. If you switch it on and the library finds no file system on the card, it formats the card. A bad connection must never get the chance to decide that.

### The checksums on the computer

Run this in the folder with the original files. It needs Python, and it only reads too:

```bash
python3 -c "import glob, zlib; [print('%08X' % zlib.crc32(open(n, 'rb').read()), n) for n in sorted(glob.glob('*.[wW][aA][vV]'))]"
```

On Windows the command may be called `python` or `py`.

### The check at power-on

A short version of what the sampler does, for your own program. Take the first lines of the test program, with the pins, and call `startCard()` instead of `SD.begin()`. It was compiled and tried in the same way, not on a board.

```cpp
bool readsTheSameTwice() {
  static uint8_t first[512], second[512];
  for (uint32_t block = 0; block < 128; block++) {
    if (!SD.readRAW(first, block) || !SD.readRAW(second, block)) {
      Serial.printf("block %lu: read failed\n", (unsigned long)block);
      return false;
    }
    if (memcmp(first, second, 512) != 0) {
      Serial.printf("block %lu: two different copies\n", (unsigned long)block);
      return false;
    }
  }
  return true;
}

uint32_t startCard() {                 // returns the speed, 0 = no card
  SPI.begin(CARD_SCK, CARD_MISO, CARD_MOSI, CARD_CS);
  for (uint32_t speed : {20000000, 10000000, 4000000}) {
    if (SD.begin(CARD_CS, SPI, speed)) {
      if (readsTheSameTwice()) return speed;
      if (speed == 4000000) {          // nothing slower to try
        Serial.println("the check failed at 4 MHz too");
        return speed;
      }
    }
    SD.end();
  }
  return 0;
}
```

If you keep many files open at once, `SD.begin()` needs to know. Its default is 5, and my sampler asks for 20: `SD.begin(CARD_CS, SPI, speed, "/sd", 20)`.

**Why read twice when there's a checksum.** Very old cards don't support it, and then the library works without. The checksum has 16 bits, so about one in 65,000 blocks of pure garbage would pass (calculated). And with a library that doesn't check, comparing is all you have.

**Compare with a slow copy.** A better reference than a second fast copy is one read at 4 MHz. A mistake that comes back in the same way at 20 MHz will probably not be there at 4. That's why the test program starts with the lowest speed.

## Where this comes from

- Samplotron: [`storage_sd.cpp`](https://github.com/jakubthedeveloper/Samplotron/blob/main/src/storage_sd.cpp), the speeds and the check, and [`sample_library.cpp`](https://github.com/jakubthedeveloper/Samplotron/blob/main/src/sample_library.cpp), the list of files
- Samplotron commits: [bc5bf11](https://github.com/jakubthedeveloper/Samplotron/commit/bc5bf11), the step to 20 MHz, [0888242](https://github.com/jakubthedeveloper/Samplotron/commit/0888242), the check, [bbf2984](https://github.com/jakubthedeveloper/Samplotron/commit/bbf2984), the reason in the log, and [e081709](https://github.com/jakubthedeveloper/Samplotron/commit/e081709), the number of files
- Samplotron: [documentation.md, "SD Card and Files"](https://github.com/jakubthedeveloper/Samplotron/blob/main/docs/documentation.md#4-sd-card-and-files)
- Arduino-ESP32: [`sd_diskio.cpp`](https://github.com/espressif/arduino-esp32/blob/3.3.9/libraries/SD/src/sd_diskio.cpp), the slow start, the checksum and the formatting
- Espressif: [the SD card example](https://github.com/espressif/esp-idf/blob/v5.5/examples/storage/sd_card/sdspi/README.md), about adapters and speed, and [pull-ups for SD cards](https://docs.espressif.com/projects/esp-idf/en/v5.5/esp32/api-reference/peripherals/sd_pullup_requirements.html)
- SdFat: [`SdFatConfig.h`](https://github.com/greiman/SdFat/blob/master/src/SdFatConfig.h), with the checksum off by default

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If all your sounds are back in the list and stay there, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/38-sd-card-that-lied.md>
