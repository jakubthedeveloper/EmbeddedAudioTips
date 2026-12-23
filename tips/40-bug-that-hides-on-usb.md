# The bug that hides when you plug in USB

> **In short:** A fault can go away as soon as you connect a computer to look for it, because the USB cable changes the power and the ground, and often restarts the program. So my sampler shows on its own screen at which step a save stopped. It also writes each preset to a new file and checks it before the old one is touched, so a failed save doesn't destroy the sounds you had.

## What went wrong

Samplotron is my sampler, built on an [ESP32](glossary.md#esp32) (a small processor board). You put a sound on each key, set how loud it plays and if it loops, and choose SAVE. All of this is the preset, one small file on the SD card.

When a save failed, the screen said only "Save ERR". If you switch off after that, everything you set since the last good save is gone, and the box starts with the old sounds on the keys.

The text was the same for every reason, and there are many. The sound has to stop, the samples have to be loaded again, and the card has to take the file.

## What I tried

The usual way to look inside such a box is a log. The program sends short messages over USB, through its [serial port](glossary.md#serial-port), and you read them on a computer in a window called the *serial monitor*. So the program got a message for every step of the save that can go wrong.

But a log needs a computer. And there is a kind of fault that goes away when you connect one. Then the log says that all is well, and you have learned nothing.

![An example in three rows, each with the screen of the sampler, the messages for a computer, and what you learn. No computer, the old text: the screen says Save ERR, nobody can read the messages, and you know only that it failed. Computer on USB with the serial monitor open, and the fault hides: the screen says Saved, the message says that the configuration is saved, and there is no fault to find. No computer, the new text: the screen says SAVE E15, the card gave back something else than was written. It is an example, not a record from my sampler. The number says at which step the save stopped, not why.](../images/save_same_fault_three_times.svg)

## What was going on

A USB cable does more than carry messages. When you plug it in to look at a fault, you also change the box:

- **Power.** If you unplug the usual supply and use USB, the board gets its power from the computer. Writing to a card takes current in short bursts, so a weak supply or a thin wire can matter exactly then.
- **[Ground](glossary.md#ground)**, the common zero of the circuit. The cable joins the ground of the box to the computer.
- **A fresh start.** On many ESP32 boards, opening the serial monitor restarts the program. Everything that happened before the save is wiped out, for example an hour of playing.

Any of these can hide a fault. So the box has to be able to report it without the cable.

## What I changed

**The screen says where it stopped.** The program remembers the number of the step it is on. If the save fails, the number stays on the screen for 15 seconds, enough to write it down or take a photo.

![A chain of six steps with the codes for each. 1, stop the sound: E03. 2, load the samples: E04 and E05. 3, build the text in memory: E06 and E07, for example not enough free memory. 4, write a new file: E08 to E10, for example the card took only a part. 5, read it back: E11 to E15, for example it differs from what was sent. 6, swap the files: E16 and E17, for example the new file can't take its place. In steps 4 and 5 the old preset is not touched. E00 is an unknown failure, and E01 and E02 mean that the save didn't start. The code tells you where the save stopped, not why.](../images/save_code_for_each_step.svg)

A code is not the reason, but it tells you where to look. E06 comes before anything is written, so you don't have to change the card. E15 means that the whole file is there and has the right size, but not the right contents.

**The program reads back what it wrote.** It used to check only if the new file made sense as a file. One wrong digit passes such a test, and then the kick would sit on the next key. Now every character has to be the same as the one that was sent. A card can also start without an error and then fail when it is read, and that is the subject of [The SD card that worked, but lied](38-sd-card-that-lied.md).

**The save waits until the samples are ready.** It used to wait 5 seconds and then give up, so with a big set of samples it could fail although nothing was broken. The loading went on in the background, and its late answer could be taken for the answer to the next save. Now there is no time limit.

**The old preset stays until the new one is good.** The first version of the sampler deleted the preset and then wrote it again. Now there are three files, and the last step only changes their names:

![The three files on the card after each step of a save, and what the sampler starts with if the power goes there. The first way, delete and write again: the preset is only a part, there is no other file, and the keys are empty. The way it is now: while the new file is written, when it is checked and when the older backup is deleted, the box starts with the old preset. When the old preset has been renamed to backup, there is no preset, and the box starts with empty keys, but the old and the new preset are both on the card, so don't save then. When the new file has been renamed to preset, it starts with the new one. Checked with the sampler's own code and a simulated card, on a computer.](../images/save_power_goes_here.svg)

If the save fails but the power stays on, the box still has the old preset, whichever step it was. This was checked in the same way, by making the steps on the card fail one at a time. The new setup stays in the sampler until you switch it off, so SAVE stays in the menu and you can try again.

A real card can also lose power in the middle of its own work and damage more than one file. So keep a copy of your presets on a computer, and wait for "Saved" before you switch off.

## Why this way

**A number and not a sentence.** A sentence that explains the fault doesn't fit on a small screen. The number is short, and the table that explains it is in the project. A new fault gets a new number, and the old numbers never change, so an old photo of the screen still means the same.

**Why one moment is left with no preset.** The card library of the ESP32 can't give a file a name that is already taken. The old preset has to move away first, so for a moment no file has the right name. My sampler doesn't look for the backup when it starts, but in your own box the program can do that, as in the [test program](#going-deeper) below.

**If the keys of a Samplotron are empty after a power cut, don't save anything**, because the next two saves write over the two good files. Switch it off and copy the whole card to a computer first. If `sampler_config.json` is missing, rename `sampler_config.bak.json` to that name, and the old preset is back. The new one is in `sampler_config.tmp.json`. If `sampler_config.json` is still there, the names are not the problem, and [the card may be hard to read](38-sd-card-that-lied.md).

**The price** is one more reading of the whole file at every save. With 16 sounds it has only about 2 KB.

## Check it on your bench

**First make a copy.** Switch the box off, take the card out and copy everything on it to a computer. Do the tests with a spare card that has the same files, if you have one.

### What makes your fault go away?

Run the box in these four ways. Each one changes one thing more:

![A test for your box in four rows. 1, its own supply and no USB cable: start here, the fault should show. 2, a power bank in the USB socket: other power. If the fault is gone from here on, look at the supply and its wires. 3, a computer with the serial monitor closed: also the ground of the computer. If the fault is gone from here on, look at the ground and the card wires, then the supply. 4, a computer with the serial monitor open: often also a restart. If it goes away only here, look at what the box did before the save. Unplug one supply before you connect another. Never leave both connected. First copy the card to a computer, and save several times in each way.](../images/save_four_ways_to_run_it.svg)

1. Turn the mixer down. Unplug the box completely between two ways, because the board must not get power from two places at once.
2. Do the same things each time: switch on, play for five minutes, then save ten times with one small change before each save. In the fourth way, open the serial monitor after the five minutes.
3. Count the failures. A fault that comes once in ten saves can also stay away by luck, so go back to the first way at the end and see if it returns.
4. If the fault goes away in the fourth way, try the first way again and save right after switching on. If that works too, look for something that grows while you play, such as memory that is never given back. You can also [open the monitor without a restart](39-one-stray-letter.md#when-your-box-is-silent-right-now). If the fault then comes back, the restart was hiding it.

If it fails in all four ways, you are lucky, because then you can read the log. How to change one thing at a time and not fool yourself is in [Unplug it until it goes quiet](03-unplug-it-until-it-goes-quiet.md).

### Is it the card or your program?

The [test program](#going-deeper) saves a small file every two seconds and needs no computer. It uses only its own three files, whose names begin with `savetest`, and doesn't touch your presets. If a save fails, it stops, and a small light blinks the number of the step.

1. Write the pins of your board into the program. The light can be an LED on the board, or your own with a 330 Ω resistor between [a pin that nothing else uses](26-pin-already-taken.md) and ground (`LIGHT_ON` is then `HIGH`). The test replaces the program in the box, so have your own ready to load again. Turn the mixer down and take the headphones off. Unplug the usual supply and take the card out. Then connect USB and upload.
2. Unplug USB and switch the box on with its usual supply, still without the card. The light should blink once, pause and repeat. Now you know that the light works.
3. Switch off, put the card in and switch on. A short flash every two seconds means a good save. Leave it for an hour.

| The light | What it means | Where to look |
|---|---|---|
| Only short flashes | Saving works when the box does nothing else | Your own program: what else does it do before and during a save? |
| 1 blink, with the card in | The card didn't start | The pins, the contacts, the format of the card |
| 2 or 3 | The new file can't be opened or written | A full card, a loose contact, the supply |
| 4, 5 or 6 | The file can't be read back, or it's different | The wires to the card, the supply, another card |
| 7 or 8 | The names can't be changed | Try another card. If it passes, copy your files and format the first one |

At the end, load your own program again and delete the three `savetest` files on a computer.

### Does your box find its backup?

Use a spare card. If you have only one, make sure that the copy is on the computer. Rename the preset file on the card, put the card back into the box and switch it on. If it starts empty although there is a backup next to it, it has the same gap as mine. Switch off without saving, and give the file its old name on the computer.

## Going deeper

**The test program.** It compiles for the ESP32 with Arduino. The function `save()` was tested on a computer with a simulated card, where it was stopped before every change and each step was made to fail. In all these cases `fileToLoad()` gave a complete file. The program was not run on a board.

```cpp
#include <SD.h>
#include <SPI.h>

// The pins of the ESP32 Audio Kit. Write the ones of your board here.
const int CARD_CS = 13, CARD_CLK = 14, CARD_MISO = 2, CARD_MOSI = 15;
const int LIGHT = 22;                   // an LED on a pin that nothing else uses
const int LIGHT_ON = LOW;               // HIGH if your LED lights on HIGH

const char *NOW = "/savetest.txt";      // the file that counts
const char *OLD = "/savetest.old";      // the one before it
const char *NEW = "/savetest.new";      // the one being written

enum Step { GOOD, NO_CARD, OPEN_NEW, WRITE_NEW, OPEN_AGAIN,
            WRONG_SIZE, DIFFERENT, KEEP_OLD, SWAP };

Step save(const char *text, size_t length) {
  File file = SD.open(NEW, FILE_WRITE);  // NOW is not touched yet
  if (!file) return OPEN_NEW;
  file.setBufferSize(512);               // write in small pieces, not at the end
  size_t written = file.write((const uint8_t *)text, length);
  file.close();
  if (written != length) return WRITE_NEW;

  file = SD.open(NEW);                   // read it back from the card
  if (!file) return OPEN_AGAIN;
  if (file.size() != length) return WRONG_SIZE;
  for (size_t i = 0; i < length; i++) {
    if (file.read() != (uint8_t)text[i]) return DIFFERENT;
  }
  file.close();

  if (SD.exists(NOW)) {
    SD.remove(OLD);
    if (!SD.rename(NOW, OLD)) return KEEP_OLD;
  }
  if (!SD.rename(NEW, NOW)) {
    SD.rename(OLD, NOW);                 // put the old one back
    return SWAP;
  }
  return GOOD;
}

const char *fileToLoad() {               // ask this when the box starts
  return SD.exists(NOW) ? NOW : OLD;
}

void blink(int times, int ms) {
  for (int i = 0; i < times; i++) {
    digitalWrite(LIGHT, LIGHT_ON);
    delay(ms);
    digitalWrite(LIGHT, !LIGHT_ON);
    delay(ms);
  }
}

void showForever(Step step) {
  while (true) {
    Serial.printf("save failed at step %d\n", step);
    blink(step, 300);
    delay(2000);
  }
}

void setup() {
  Serial.begin(115200);
  pinMode(LIGHT, OUTPUT);
  digitalWrite(LIGHT, !LIGHT_ON);
  delay(1000);
  SPI.begin(CARD_CLK, CARD_MISO, CARD_MOSI, CARD_CS);
  if (!SD.begin(CARD_CS, SPI)) showForever(NO_CARD);
  Serial.printf("start, the last good file: %s\n",
                SD.exists(fileToLoad()) ? fileToLoad() : "none yet");
}

void loop() {
  static char text[2000];
  static int number = 0;
  number++;
  for (size_t i = 0; i < sizeof(text); i++) text[i] = 'A' + (i + number) % 26;

  Step step = save(text, sizeof(text));
  if (step != GOOD) showForever(step);
  Serial.printf("save %d is good\n", number);
  blink(1, 50);                          // a short flash: saved
  delay(2000);
}
```

The pins are those of the ESP32 Audio Kit. GPIO22 has a small light there, but in my sampler MIDI comes in on this pin, so I would need another one.

Start the card in the same way as in your own program. If you give `SD.begin()` a higher speed there, give it here too, because a speed that is too high for the wires can be the fault you are looking for.

**Put the numbers into your own program.** One variable is enough. Set it before each step, and leave it alone when something fails:

```cpp
int step = 0;                            // shown if the save fails

bool savePreset() {
  step = 3;
  if (!stopTheSound()) return false;     // the screen shows E03
  step = 4;
  if (!loadTheSamples()) return false;   // the screen shows E04
  step = 8;
  if (!writeTheFile()) return false;     // and so on
  return true;
}
```

The step has to be set before the work and not after it. Otherwise the screen shows the last thing that went well.

**"Written" doesn't mean that it's on the card.** The program often puts the data in a [buffer](glossary.md#buffer) first, a piece of memory where it waits, and `file.write()` can report success before the card has everything. That's one more reason to close the file, open it again and compare.

**Small pieces.** My sampler writes the preset 512 bytes at a time, the size of one sector on the card, and sends each piece to the card before the next. The test program uses the same small buffer, but it doesn't send each piece separately. The buffer matters there too: the library keeps 4096 bytes by default (checked in version 3.3.9), so a full card would show up only when the file is closed, as 5 blinks and not 3.

## Where this comes from

All in the public [Samplotron](https://github.com/jakubthedeveloper/Samplotron) repository:

- [The list of codes](https://github.com/jakubthedeveloper/Samplotron/blob/main/docs/save-errors.md) and [`save_diagnostics.h`](https://github.com/jakubthedeveloper/Samplotron/blob/main/include/save_diagnostics.h), where they are numbered
- [`settings_store.cpp`](https://github.com/jakubthedeveloper/Samplotron/blob/main/src/settings_store.cpp), which writes, checks and swaps the files, and [`sampler_save_service.cpp`](https://github.com/jakubthedeveloper/Samplotron/blob/main/src/sampler_save_service.cpp), the steps before it
- Commits: [the new file and the backup](https://github.com/jakubthedeveloper/Samplotron/commit/0f88fc7), [the messages and the full comparison](https://github.com/jakubthedeveloper/Samplotron/commit/10b55ac), [the codes on the screen](https://github.com/jakubthedeveloper/Samplotron/commit/78188de)

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If your box can now tell you itself where a save stopped, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/40-bug-that-hides-on-usb.md>
