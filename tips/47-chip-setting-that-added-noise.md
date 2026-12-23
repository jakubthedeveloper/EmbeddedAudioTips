# The chip setting that added noise

> **In short:** My sampler only plays, so its program switched off the recording half of the audio chip. One of these settings made the output noisy. I put back that one [register](glossary.md#register) (a numbered place for settings in the chip), left everything else as it was, and the noise was gone. A setting that looks harmless on paper still has to be tested on your own board, alone.

## What I heard

Samplotron is my sampler. Its sounds come from a memory card, so nothing is ever recorded through its inputs. But its *codec*, the chip that turns numbers into sound and back, has a recording half too, and that half was running all the time.

It made sense to switch it off. The new program did it in several places at once, and after that there was noise at the output that hadn't been there before.

## Why it looked harmless

The setting that made the noise is one register with eight switches. By the [datasheet](glossary.md#datasheet) this register has separate switches for recording and for playing, and the program switched off only the ones for recording.

The value it wrote there is not a strange one either. The maker's own user guide gives it as the last step for a device that only plays. But there it belongs to a whole start-up recipe, and my program sets some of the other registers differently. When you take one line out of a recipe, you have to test it with the rest of your own program.

## What worked

Two registers switch off the recording half. One is for the inputs and the converters, the other for their clock, logic and reference voltage. I put the second one back to its old value and changed nothing else.

![The audio chip of my sampler, an ES8388, drawn twice. First try: in the recording half the inputs and converters are off (register 0x03 = 0xFC), and the clock, logic and reference are off too (register 0x02 = 0xAA). The playing half is on, and there is noise at the output. Now: the inputs and converters are still off, but the clock, logic and reference are on again (register 0x02 = 0x00), and there is no noise. Nothing is recorded in either case, and everything else in the program was the same. Tested on one board.](../images/setting_two_halves.svg)

I tested it on the device and the noise was gone. Only one thing had changed, so I knew which setting was behind it. The test doesn't say how the noise gets to the output inside the chip, but I didn't need that to choose the value.

## Why this way

The first register could stay as it was, so the inputs, the converters and the supply for microphones are still off. Only the setting that added noise went back.

The price is a little power. By the datasheet the codec takes 31 mW when it plays and 59 mW when it plays and records, both at 3.3 V. This one setting could save only a part of the difference, and my sampler runs from a power supply, not from a battery. So the choice was easy.

## Check it on your bench

This works with any codec that lets you change its settings while it plays.

**Switch the speakers off and take the headphones off your ears before every start and every change of a setting.** A codec can click, thump or suddenly get very loud. Leave the settings for volume and supply voltage out of this test, because a wrong one can be much too loud or damage something.

### If you changed many settings and now there is noise

Go back to the settings that worked and check that they are still quiet. If they aren't, the noise comes from somewhere else, and [Unplug it until it goes quiet](03-unplug-it-until-it-goes-quiet.md) shows how to look for it.

If they are quiet, try half of the changes at a time instead of one by one. **After every upload turn the channel down and switch the power off and on, USB too.** A reset isn't enough, because on my board it restarts only the ESP32. The codec stays powered and keeps every setting that the new program doesn't write.

Here is a made-up example with sixteen settings.

![A made-up example of finding one bad setting among sixteen changed ones. Before: all 16 have their old value, quiet. All new: all 16 have their new value, and there is noise. Test 1: only 1 to 8 are new, quiet, so it is one of 9 to 16. Test 2: only 9 to 12 are new, noise, so it is one of these. Test 3: only 9 and 10 are new, quiet, so it is 11 or 12. Test 4: only 11 is new, noise, so it is 11. Proof: all are new and only 11 is old, quiet, so it is 11 alone. Before every start: mixer down, headphones off your ears.](../images/setting_halving.svg)

The picture tests one half each time. If every test is quiet, or the last line is still noisy, test the other half alone too. If both halves are quiet alone, it takes two of the settings together to make the noise. Settings that belong together, such as those for the clock and the format of the sound, stay in the same half.

Don't skip the last line, because it shows that nothing else adds noise. It's the test I did on my sampler.

### If you want to compare two values of one setting

The ear is fine for a big difference. For a small one, let the program switch the setting back and forth and record it. Then both values go through the same cables and the same knobs.

1. Find the setting in the datasheet and read what every bit of it does. Write down the value you have now. That's A, and the new one is B.
2. Turn the channel down, then connect the line or headphone output to a line input of a mixer or an audio interface, [never the speaker terminals](08-speaker-terminals-are-not-a-line-output.md). Play a normal sound and bring the channel up until the loudest moments reach about −12 [dBFS](glossary.md#dbfs). Mark the position of the knobs and turn the channel down.
3. Add [the program below](#the-program) to yours. The box has to play silence during the whole test, which means [a running stream of zeros, not a stopped one](05-noise-at-switch-on.md). Some codecs switch their output off by themselves when they get only zeros. If yours has such an "auto mute", disable it for the test.
4. If the box has its own power supply, check first that USB may be connected at the same time. Upload the program with the channel still down and open the monitor of the [serial port](glossary.md#serial-port). In the first minute the box stays at A. **Speakers off and headphones off your ears until the end of the test.** Then bring the channel up slowly to your mark.
5. Start recording when you see "part 1", at most two seconds later. Six parts follow, 10 seconds each. At "the end" stop and turn the channel down.
6. Read the noise of each part, as shown [below](#read-the-noise-of-each-part), and compare. The levels here are made up.

![Three examples of the noise level in a recording of six parts, where the setting goes A, B, A, B, A, B. The numbers are made up. 1, B adds noise: the A parts are all near -71 dBFS and the B parts near -62, so every B is louder than every A. Keep A. 2, no difference: all six are within half a decibel. This setup hears no difference, so choose for another reason. 3, the setup moves: the level climbs from -71 to -61 through all six, so the A parts differ from each other as well. Find what drifts and repeat.](../images/setting_in_turns.svg)

If you see no difference, turn the channel down, switch the box off, leave the cable in, bring the channel back to the mark and record once more. If that is just as loud, you were measuring the mixer and not the codec. Turn the channel down again before you switch the box on.

One number can miss a thin whistle, so listen to the recording too, with the volume low at first. If you hear a tone, [its pitch can lead you to its source](02-what-is-that-hum.md).

At the end remove the test, write the better value into the start of your program and upload it with the channel down. Switch the power off and on, USB too, because a reset can leave old settings in the codec. Leave USB unplugged if you play without it. Then bring the level up slowly and listen once more, also with music.

## Going deeper

### The register

The chip is an ES8388 and the register is `0x02`, called Chip Power Management. In the noisy version it held `0xAA`:

![The value 0xAA in register 0x02 of the ES8388, written as eight bits: 1 0 1 0 1 0 1 0. From left to right they are the logic, the state machine, the clock and the reference voltage, each one first for recording and then for playing. All four recording bits are 1, which means reset, reset, stopped and off. All four playing bits are 0, which means working. In this register nothing on the playing side is switched off, but on my board this value added noise.](../images/setting_eight_bits.svg)

The user guide has a start-up recipe for each of these uses, and all three end with this register:

| The device | Value of `0x02` |
|---|---|
| plays and records | `0x00` |
| only records | `0x55` |
| only plays | `0xAA` |

The rest of the recipe isn't the same as my program. Register `0x00`, for example, is `0x05` there and `0x12` in mine.

In another chapter the same guide says that the bits of this register must be zero when the chip starts up. So reading alone doesn't settle it.

My sampler uses `0x00` although it only plays. `0x03`, the ADC Power Management, stays at `0xFC`, which is also its value after power-on. A test on the computer checks that the program never writes anything else to these two. It can't hear noise, it only guards the values.

### The program

It switches one setting between two values. Change the four numbers at the top. It was compiled for the ESP32 and run on a computer with a pretend codec, but not on a board.

```cpp
#include <Wire.h>

constexpr uint8_t CODEC = 0x10;    // address of your codec
constexpr uint8_t REG = 0x02;      // the setting you want to test
constexpr uint8_t VALUE_A = 0x00;  // the value you have now
constexpr uint8_t VALUE_B = 0xAA;  // the value you want to try

int writeSetting(TwoWire &bus, uint8_t value) {
    bus.beginTransmission(CODEC);
    bus.write(REG);
    bus.write(value);
    if (bus.endTransmission() != 0) return -1;
    bus.beginTransmission(CODEC);
    bus.write(REG);
    if (bus.endTransmission(false) != 0) return -1;
    if (bus.requestFrom(CODEC, static_cast<uint8_t>(1)) != 1) return -1;
    return bus.read();             // what the codec really holds now
}

void compareSetting(TwoWire &bus) {
    static int part = -1;          // 0 is the time to set the level
    static uint32_t since = 0;
    if (part > 6) return;          // the test is over
    const uint32_t length = part == 0 ? 60000 : 10000;
    if (part >= 0 && millis() - since < length) return;

    since = millis();
    ++part;
    const bool b = part > 0 && part < 7 && part % 2 == 0;
    const int held = writeSetting(bus, b ? VALUE_B : VALUE_A);
    if (part == 0) Serial.print("value A for a minute, bring up the level");
    else if (part > 6) Serial.print("the end, value A stays");
    else Serial.printf("part %d, value %c", part, b ? 'B' : 'A');
    if (held < 0) Serial.println(": the codec does not answer");
    else Serial.printf(": the codec holds 0x%02X\n", held);
}
```

Call `compareSetting(Wire)` in `loop()`, after the codec is set up and unmuted, with the I2C bus your codec is on (`Wire` or `Wire1`). It never waits, so the sound can go on. The number at the end of each line is read back from the codec. If it isn't the one you wrote, the comparison means nothing.

Some codecs have longer registers or can't be read. Then change only `writeSetting`.

### Read the noise of each part

This needs the free program `ffmpeg`. It takes five seconds from part 1:

```bash
ffmpeg -i noise.wav -af "highpass=f=20,atrim=2:7,astats=measure_perchannel=none" -f null -
```

Look for `RMS level dB` in the result. For the other parts write `12:17`, `22:27`, `32:37`, `42:47` and `52:57` in place of `2:7`. The seconds at the edges are left out, because the change itself can click, and because the recording can start up to two seconds late. The command was tried on a made-up recording with a known difference, also with a late start.

## Where this comes from

- Samplotron: [the commit with the new settings](https://github.com/jakubthedeveloper/Samplotron/commit/c7d32b2), with the value that added noise and the test on the device
- Samplotron: [documentation.md](https://github.com/jakubthedeveloper/Samplotron/blob/main/docs/documentation.md#audio-output-grounding-and-power), with all the settings for playing only, and [`codec_es8388.cpp`](https://github.com/jakubthedeveloper/Samplotron/blob/main/src/codec_es8388.cpp), the code
- DubVoxBox: [FACTS.md](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/platform/FACTS.md), what the reset button does on this board
- Everest Semiconductor: [ES8388 datasheet](https://www.armdesigner.com/download/ES8388_datasheet.pdf) (revision 5.0, sections 6.1.1, 6.1.3, 6.1.4 and 8.5) and [ES8388 user guide](https://dl.radxa.com/rock2/docs/hw/ds/ES8388%20user%20Guide.pdf) (2011, sections 6 and 10)

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If you found the setting that made your box noisy, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/47-chip-setting-that-added-noise.md>
