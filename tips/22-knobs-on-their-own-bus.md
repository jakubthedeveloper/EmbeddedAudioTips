# Can my knobs share I2C wires with the audio chip?

> **In short:** I2C is a pair of wires that many chips can share, but if one of them holds a wire down, all the others go quiet too. The audio chip gets its settings over such a pair when you switch the box on, and without them there is no sound. In my boxes the panel has its own pair, so a stuck wire there can't block the settings. The program must also be able to start without the panel, or the box stays silent anyway.

## The question

RudeBox, my drum synth, Samplotron, my sampler, and DubVoxBox, my echo, all run on the ESP32 Audio Kit V2.2. It's a ready-made board with a small processor (the ESP32) and a *[codec](glossary.md#codec)*, the chip that turns sound into numbers and back.

The knobs and keys need chips too. A *converter* turns the position of a knob into a number, and an *expander* reads many keys at once ([Sixteen keys on two wires](24-sixteen-keys-on-two-wires.md) shows how). They talk to the ESP32 over *I2C*, a connection made for sharing: two wires, and every chip on them has its own number, called an *address*.

The codec on the board already uses I2C. So why not put the knobs on the same two wires?

## What was going on

The codec has two connections with similar names, and it helps to keep them apart. I2S carries the sound. I2C carries only the settings, such as volumes and which input to use.

![The connections inside DubVoxBox. The ESP32 and the codec sit together in one metal module. Outside it is the panel, with the knob converter ADS7830 at address 0x48. Its two I2C wires, SDA on GPIO23 and SCL on GPIO18, go into the module to the ESP32. They are for the panel only and carry the positions of the knobs, 100 times a second. The codec ES8388, at address 0x10, has two other I2C wires, SDA on GPIO33 and SCL on GPIO32. They stay inside the module, are for the codec only and carry its settings, only at switch-on. A third link between the ESP32 and the codec, I2S, carries the sound in both directions, all the time. The codec has an analog input and an analog output, which leave the module. Other boards can use other pins.](../images/own_bus_three_links.svg)

So the knobs would not get in the way of the sound itself. They would share the wires that prepare the codec.

On those wires nobody pushes the voltage up. A resistor, the *pull-up*, holds each wire at 3.3 V, and a chip that wants to say something pulls it down to 0 V for a moment and lets go. SDA carries the data and SCL the beat, like a metronome.

![The principle of one I2C wire, SDA, drawn twice. A pull-up resistor, for example 4.7 kilohms, connects the wire to 3.3 volts, never to 5 volts. The ESP32, the knobs and the codec each have a switch to ground and can only pull the wire down. On the left everybody lets go in time, so the wire goes up and down and carries data. On the right the knobs don't let go. The wire stays at 0 volts and nobody else can talk. The second wire, SCL, works the same way.](../images/own_bus_one_low_stops_all.svg)

This is why sharing is so easy, and also its weak side. One chip that doesn't let go blocks everybody. It can happen when the ESP32 restarts in the middle of a reading and the other chip still waits to finish its answer, or simply when a wire in the panel touches [ground](glossary.md#ground).

## Why the codec stays alone

**On this board I couldn't share them anyway.** The codec's wires run inside the metal module, and on the drawing of the board they don't come out to any contact. The two pins I use for the panel do.

**Where you can choose, keep them apart.** The panel is the part with long wires, solder joints and things that people turn. On shared wires one bad joint there could leave the codec without its settings.

![What follows from the design, not a test. A panel wire touches ground and you switch the box on. With one pair of wires for both, the panel blocks them, the codec gets no settings and there is no sound. With a pair for each, the knobs don't work, but the codec gets its settings and the box can play, if the program doesn't wait for the panel.](../images/own_bus_panel_fault.svg)

Two other reasons sound good, but they don't matter here. The addresses would not clash, because the codec has 0x10 and my panel chips have 0x48, 0x27 and 0x3C or 0x3D. Speed is no problem either, because after the start my programs leave the codec's I2C wires alone.

### Separate wires are only half of it

The program must also be able to go on without the panel. In DubVoxBox one half of the processor (a *core*) makes the sound and the other one reads the knobs, so a slow or failed reading can't make a gap in the sound. How the positions get from one to the other is in [Can reading the knobs make gaps in the sound?](29-two-cores.md) After a failed reading the box keeps the last positions of the knobs, which a unit test checks.

RudeBox is simpler. If the converter doesn't answer at switch-on, the program stops and the box stays silent, even though the codec has its settings. If your box has to play on stage, let it start with safe values instead.

## One pair for each chip is too much

The ESP32 has only two I2C *controllers*, the parts that run such a pair, so a pair for each chip runs out quickly. An early version of Samplotron had three pairs: one for the codec, one for the screen and one for the expander. Now the screen and the expander share a pair, and the codec has the other. This also freed two pins, and [MIDI](glossary.md#midi) IN is on one of them.

So don't split by chip. Put everything on the panel together, and leave the codec alone. The price is that the panel chips wait for each other: one full picture on Samplotron's screen keeps the wires busy for at least 23 ms (calculated), and the keys are read after it.

## Which pins to use

![The six pins of header P2 on the ESP32 Audio Kit V2.2, in the order of its schematic. Pin 1, GPIO21, switches the speaker amplifiers; my boxes keep them off, except RudeBox. Pin 2, GPIO22, has a small LED on the board; I use it for the panel light or MIDI in. Pin 3, GPIO19, has a small LED and the button KEY3; not used. Pin 4, GPIO23, has the button KEY4 and is SDA of the panel. Pin 5, GPIO18, has the button KEY5 and is SCL of the panel. Pin 6, GPIO5, has the button KEY6 and is read by the ESP32 at start; in the sampler it takes a signal from the expander. KEY4 and KEY5 pull the panel's wires toward ground, so don't press them while you play. Other boards can differ.](../images/own_bus_header_pins.svg)

[GPIO23](glossary.md#gpio) and GPIO18 are the easiest to take. Each has only a button, with a few resistors and a capacitor around it, and my panels work on these pins. This header has no supply. Take 3.3 V and ground from P4, a small header with only these two, and check on the schematic which pin is which.

Keep the panel away from these pins, which also come out to a header:

- **GPIO21** switches the speaker amplifiers. A pull-up there could turn them on.
- **GPIO0** carries the clock of the codec. Anything else on it can disturb the sound.
- **GPIO12** is read at start and sets the voltage of the flash memory, where the program is stored. A pull-up there can stop the board from starting.
- **GPIO13, 14 and 15** go to the SD card slot.

How to check any other pin is in [Is this pin of my ESP32 really free?](26-pin-already-taken.md)

On other ESP32 boards also leave out GPIO34 to 39, which are only inputs and can't pull a wire down, and GPIO6 to 11, which belong to the flash memory.

**Boards with the same name are not all wired the same.** The module maker's own drawing shows the codec's I2C on GPIO18 and GPIO23, exactly where my panel is. Mine is wired as in the first picture. The scan below shows which one you have, so do it before you solder.

## Three things that can break it

- **Never let 5 V onto the wires.** Many small modules have the pull-ups on board, connected to the module's own supply. If you power such a module from 5 V, it puts 5 V on the pins of the ESP32, which are made for 3.3 V. Power it from 3.3 V.
- **Unplug the box before you connect or disconnect a wire**, USB too. If ground or 3.3 V lets go first, current can go through the data wires into a chip without power.
- **After a blocked wire, unplug the box for a moment.** The RST button restarts the ESP32, but the other chips keep their power and can go on holding the wire.

## Check it on your bench

A *scan* calls every address and lists the ones that answer. The program for it is in [Going deeper](#going-deeper). It makes no sound, but turn the mixer down anyway.

### Before you solder

1. Leave the panel disconnected. Plug in the USB cable. The board has two USB sockets, and only one of them goes to the serial chip (USB2 on the schematic). The other gives only power, so if the computer finds no [serial port](glossary.md#serial-port), use the other socket. Load the scan and open the serial monitor at 115200.
2. With my wiring the codec's pair shows `0x10` and the panel's pair shows nothing.
3. If the codec's pair is empty, change the panel's pins in the scan to 18 for SDA and 23 for SCL. If `0x10` appears there, your board has the codec on these two pins. Then don't use them for the panel, and look for another pair in the drawing of your board.
4. If a different address appears on the codec's pair, your board has another codec, but the pair is taken all the same. If nothing appears on either, find the codec's pins in the drawing of your board before you connect anything.

### The panel

1. Unplug everything. Connect only ground and 3.3 V to the module, not SDA and SCL.
2. Plug in and measure the voltage from the module's SDA to ground, then from its SCL to ground. About 3.3 V is right. **If you see more than 3.6 V, don't connect it**, and check which supply the module gets. If you see about 0 V or a number that wanders, the module probably has no pull-ups. Unplug, add 4.7 kΩ from SDA to 3.3 V and another one from SCL to 3.3 V, and measure again.
3. Unplug, connect SDA and SCL, plug in and scan. Each chip should give one address.

| What you see | What to check |
|---|---|
| Nothing on the panel's pair | SDA and SCL swapped, no ground or no 3.3 V. Then measure both wires: one that stays at 0 V is being held down. If the list also takes several seconds to finish, a wire probably doesn't go up: something holds it down, or its pull-up is missing. |
| One chip is missing | Its power and its joints. |
| A different address than you expected | The address jumpers on the module. My sampler's code first looked for the expander at 0x20, but on my module, with the jumpers open, it is 0x27. |
| Fewer addresses than chips | Two chips with the same address. Change a jumper on one of them. |
| It changes from scan to scan | Loose joints, long wires or weak pull-ups. |

### Does the box play without the panel?

1. Load your own program again. Turn the mixer down and unplug the box. Take off the panel's SDA wire, plug in and bring the mixer up a little.
2. Play something. If there is sound, the box can live without its knobs. If it stays silent, the program probably waits for the panel.
3. Turn the mixer down, unplug, connect SDA again and plug in.
4. The next test works only on the Audio Kit and only if your SDA is on GPIO23. If the scan found the codec on GPIO18 and 23, skip it, because the button would pull on the codec's wire. Bring the mixer up a little, play a long sound and hold KEY4, which pulls GPIO23 toward ground through a resistor. The knobs should stop working and the sound should go on. If the sound stutters, it waits for the panel. If the knobs still work, the button doesn't pull hard enough, and this step tells you nothing.
5. Let go. If the knobs don't come back, turn the mixer down and unplug the box for a moment.

If the knobs answer but their values tremble, the wires are fine. That is a different problem, and [Knobs that stand still](20-knobs-that-stand-still.md) is about it.

## Going deeper

**The scan.** This short version was compiled for the ESP32 with Arduino, but not run on a board:

```cpp
#include <Arduino.h>
#include <Wire.h>

TwoWire codecWire(1);                  // the second I2C controller

void scan(TwoWire& bus, const char* name) {
  Serial.println(name);
  for (uint8_t address = 0x08; address <= 0x77; ++address) {
    bus.beginTransmission(address);
    if (bus.endTransmission() == 0) Serial.printf("  0x%02X\n", address);
  }
}

void setup() {
  pinMode(21, OUTPUT);
  digitalWrite(21, LOW);               // speaker amplifiers off
  Serial.begin(115200);
  Wire.begin(23, 18, 100000);          // panel: SDA, SCL, speed
  codecWire.begin(33, 32, 100000);     // codec
}

void loop() {
  scan(Wire, "panel, 23/18:");
  scan(codecWire, "codec, 33/32:");
  delay(5000);
}
```

The scan is slow (100 kHz) to give weak wiring a chance. My boxes use 400 kHz on both pairs.

**Letting the codec go.** DubVoxBox writes the settings, reads each one back and then closes the codec's pair with `end()`. This also frees its interrupt, which would otherwise stay on the core that makes the sound. In which order to wake up the codec and the sound is in [My box makes a noise when I switch it on](05-noise-at-switch-on.md).

**How long the knobs take.** One reading of all eight inputs of the converter takes about 3 ms in DubVoxBox (measured), out of every 10 ms.

**The pull-ups.** A wire goes down fast, because a chip pulls it, but it goes up only as fast as the resistor can fill the wire and the inputs on it, which behave like a small capacitor. The more wire and the more chips, the slower it gets. This is how much capacitance each pull-up can handle, calculated from the rise times in the converter's datasheet (1000 ns and 300 ns):

| Pull-up | at 100 kHz | at 400 kHz |
|---|---|---|
| 45 kΩ, inside the ESP32 | 26 pF | 8 pF |
| 10 kΩ | 118 pF | 35 pF |
| 4.7 kΩ | 251 pF | 75 pF |
| 2.2 kΩ | the limit of 400 pF | 161 pF |

The Arduino library turns on the pull-ups inside the ESP32, but as you can see, they are too weak to count on. Pull-ups on several modules work in parallel, so two of 4.7 kΩ make 2.35 kΩ. Don't go below about 1 kΩ, because the converter is only promised to pull a wire low enough at 3 mA (calculated for 3.3 V).

**23 ms for a picture.** The screen has 128 × 64 dots, which is 1024 bytes, and each byte takes 9 beats:

```text
1024 × 9 / 400,000 = 0.023 s
```

## Where this comes from

- RudeBox: [README, "Potentiometer wiring"](https://github.com/jakubthedeveloper/RudeBox/blob/main/README.md#potentiometer-wiring), [`ads7830.cpp`](https://github.com/jakubthedeveloper/RudeBox/blob/main/src/ads7830.cpp) and [`es8388.cpp`](https://github.com/jakubthedeveloper/RudeBox/blob/main/src/es8388.cpp), the two pairs, and [`application.cpp`](https://github.com/jakubthedeveloper/RudeBox/blob/main/src/application.cpp), the stop at switch-on
- Samplotron: [documentation, "Pinout and buses"](https://github.com/jakubthedeveloper/Samplotron/blob/main/docs/documentation.md#2-pinout-and-buses) and [`pins.h`](https://github.com/jakubthedeveloper/Samplotron/blob/main/include/pins.h)
- Samplotron: commits [eb82baa](https://github.com/jakubthedeveloper/Samplotron/commit/eb82baa), three pairs, and [af8156c](https://github.com/jakubthedeveloper/Samplotron/commit/af8156c), two pairs and the new address
- DubVoxBox: [`audio_port.cpp`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/lib/fx_device_drivers/src/audio_port.cpp), the codec's settings, [`control_task.cpp`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/lib/fx_device_drivers/src/control_task.cpp), the knobs on the other core, and [`test_control_step.cpp`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/test/test_device/test_control_step.cpp), the test of a failed reading
- DubVoxBox: [the plan of the program](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/FX_CORE_PLAN.md), section 4.3, why the sound never waits for the knobs, [measurements on the device](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/device/stage-2.md), and [platform facts](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/platform/FACTS.md), the two ways the module is wired, and [the build guide](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/building.md), the boards with another codec
- [Schematic of the Audio Kit V2.2](https://github.com/johnradford49/ESP32-Audio-Kit/blob/main/esp32-audio-kit_v2.2_sch.pdf), the pins, headers, USB sockets, buttons and LEDs
- [ESP32 datasheet](https://documentation.espressif.com/esp32_datasheet_en.pdf), the two controllers, the pins read at start and the highest voltage, and [ADS7830 datasheet](https://www.ti.com/lit/ds/symlink/ads7830.pdf), the rise times

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If this page helped you decide where to connect your knobs, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/22-knobs-on-their-own-bus.md>
