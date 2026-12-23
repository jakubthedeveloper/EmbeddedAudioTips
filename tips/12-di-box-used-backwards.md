# Can a DI box used backwards be a microphone input?

> **In short:** Yes, if the DI box is passive, because there is only a transformer inside and a transformer works in both directions. Backwards it makes the small signal of a microphone about ten times bigger (calculated for a typical 1:10 box). That is how my microphone gets into my echo box. The input behind it must be easy to drive, or the microphone gets quieter.

## The question

DubVoxBox is my delay and reverb box for voice and melodica, built on an ESP32 (a small processor board). One microphone, a Shure SM58, is there for both. Its signal is only a few hundredths of a volt, even with a loud voice close to it (calculated), and the [line input](glossary.md#line-level) of an audio board expects much more, up to about 1 V on mine.

So the signal has to get bigger before it reaches the electronics. The first part that does this in my setup is a DI box, connected the wrong way round:

SM58 -> reversed DI box -> GAIN -> the rest of the box

## What was going on

A DI box normally stands between an instrument and a mixer. A guitar or a keyboard goes into its jack socket, and a smaller signal comes out of its XLR socket (the round one with three contacts). The mixer can then take it with a microphone input, through a long cable.

A *passive* DI box does this with a *transformer*, which is two coils of wire on one piece of iron. The coils don't touch, but a changing current in one makes a voltage in the other. The coil with more turns has the higher voltage, and it doesn't matter which coil you feed. So the same box that makes a guitar smaller makes a microphone bigger.

![A passive DI box drawn twice, with ten turns on the jack side of its transformer for every turn on the XLR side. Forwards, a guitar with 1 volt, as an example, goes into the jack and 0.1 volt comes out of the XLR for the microphone input of a mixer. Backwards, 0.04 volt from a loud voice close to an SM58 goes into the XLR and 0.4 volt comes out of the jack for the GAIN input of my box. Calculated for a typical 1:10 box without load. An active DI box works only forwards.](../images/di_box_both_ways.svg)

This is not free energy. The voltage goes up, but the current that you can take goes down, and this matters for what you connect next.

An *active* DI box has an amplifier inside, which has an input and an output, so it doesn't work backwards. If the box needs a battery or phantom power (48 V that a mixer sends up the microphone cable), it's active.

## What to connect

![The connection, step by step. A dynamic microphone, not one that needs phantom power, because a DI box can't pass it on. A microphone cable. A female to female XLR adapter, with holes on both sides, because the XLR of the DI box has pins, as on mine, and so does the end of the cable. A passive DI box used backwards, with PAD off, and with GROUND LIFT off at the start. A mono jack cable. An input with a high impedance, 470,000 ohms in my box, with GAIN and the mixer turned down at the start. The advice about the switches is general.](../images/di_box_backwards_cables.svg)

The adapter is easy to forget. The XLR on my DI boxes has pins, because it's made as an output, and a microphone cable ends with pins too. So the two don't fit, and I put the adapter between them.

A *dynamic* microphone, like the SM58, makes its signal without any power. Most condenser microphones need phantom power, and they would stay silent here.

A DI box gives one fixed step and has no knob. In my box the GAIN stage comes right after it and adds up to 12 [dB](glossary.md#db) more, which is about four times (calculated). How it's built is in [The little board between a microphone and an ESP32](11-board-between-microphone-and-esp32.md).

## Where it can go wrong

### The input is too heavy a load

An input takes a little current from whatever feeds it. How little depends on its *[impedance](glossary.md#impedance)*, given in ohms: the more ohms, the less it takes. Through a reversed DI box the microphone has to give ten times that current, at a tenth of the voltage, so to the microphone the input seems to have a hundred times fewer ohms and is much harder to drive.

![A microphone feeds two different inputs through a reversed 1:10 DI box. LINE IN of the ESP32 board has 20,000 ohms and the microphone sees 200 ohms, a heavy load: it gets quieter and the tone may change. The GAIN input of my analog board has 470,000 ohms and the microphone sees 4,700 ohms, an easy load: almost all of the voltage stays. Calculated for a typical 1:10 box.](../images/di_box_load_on_the_mic.svg)

As a general rule, a microphone wants to see several times more ohms than it has itself, and stage microphones usually have a few hundred. So 200 Ω is too little and 4,700 Ω is fine. In my box the DI box feeds the GAIN stage, not the line input of the ESP32 board.

If you don't build your own stage, look for an input made for an electric guitar. It's often called "instrument" or "Hi-Z", and it has a high impedance too.

### The signal is already big

A mixer can also feed a reversed DI box, and I test my box that way, from an *aux send* (an extra output with its own level knob on each channel). It has to be turned down to about the level of a microphone. At its normal level, *line level*, the DI box makes it far too big.

![Bars of voltage before and after a reversed DI box. A loud voice close to an SM58: 0.04 volt before, 0.4 volt after. A mixer's aux send at line level, plus 4 dBu: 1.2 volts before, 12 volts after. A line marks about 1.4 volts: more than that can damage my audio chip when the DI box goes straight into LINE IN. Turn the aux send and the aux master all the way down before you connect the cable. Calculated for a typical 1:10 box without load. A real transformer may distort before it reaches 12 volts.](../images/di_box_mic_or_mixer.svg)

**This can damage the input. Turn the aux send and the aux master all the way down before you connect the cable, every time.** Then bring them up slowly and watch the level. The level on the mixer is the only protection, also with a GAIN stage in between. Mine runs from 9 V, and nothing in front of it cuts off a signal that is too big.

For the mixer you need a cable from a 6.3 mm stereo (TRS) jack plug to an XLR. If your DI box has an XLR with pins, take a cable with holes at that end, and you don't need the adapter.

If you want to connect a line output for good, leave the DI box out and make the signal smaller instead. [Protecting an input without spoiling the sound](13-protecting-an-input.md) shows how.

## Check it on your bench

First find out how much your own DI box does. You need a meter that shows millivolts AC and something that plays a steady low note, for example a synth.

1. Switch PAD off and leave the XLR socket empty.
2. Connect the synth to the jack input, so forwards, and hold the note.
3. Measure the AC voltage between tip and [sleeve](glossary.md#tip-and-sleeve) of the jack signal. If your DI box has a second jack (THRU or LINK), put a loose jack plug in it and measure there. If it has only one, unscrew the cover of the plug on the synth cable, plug it in again and measure on its two contacts.
4. Measure between pins 2 and 3 of the XLR and divide the first number by the second. A typical box gives about 10 to 12. If you get much more, check PAD again. Backwards, the box makes the microphone bigger by about the same number.
5. Turn the synth down and unplug it.

Then try it with the microphone:

1. Turn the mixer or the headphones down and switch your box off.
2. Connect everything as in the drawing, with GAIN at its lowest.
3. Switch the box on, wait a moment and bring the mixer up slowly. Keep the microphone away from the speakers.
4. Speak, then sing as loud as you will on stage, and turn GAIN up until the loudest notes are just below distortion. [A clip light](15-clip-light-comparator-or-code.md) helps here, but with GAIN low it can stay dark while the input is already distorting, so trust your ears.

What you may hear:

- **Clean and loud enough:** you are done.
- **Distorted with GAIN at its lowest:** the signal is already too big for the input. The knob changes only what comes out of the GAIN stage, so move away from the microphone a little.
- **Quiet or dull:** the input is probably too heavy a load, or PAD is on.
- **Nothing:** check the adapter, and check that the DI box is not an active one.
- **Hum:** turn the mixer down, move the GROUND LIFT switch, bring the mixer up again and compare. It separates the grounds of the two sides, which helps with a [ground loop](06-ground-loop-with-the-mixer.md), but it can also leave the microphone cable without its shield.

If you test with a mixer instead of a microphone, find the channel where your box comes back and turn its send to the same aux all the way down. Otherwise the sound goes around in a circle and can get very loud.

## Going deeper

**The numbers.** Ten times the voltage is +20 dB. Impedance changes with the square of the ratio, so 1:10 gives 470 kΩ / 100 = 4.7 kΩ. With 1:12 it's 470 kΩ / 144 = 3.3 kΩ, and a 20 kΩ line input becomes about 140 Ω.

This is what comes out of the DI box and what the codec (the chip that turns sound into numbers) makes of it. It's calculated for the DI box straight into LINE IN, with +20 dB and no load, so the real levels are lower. dBu is a scale of voltage where 0 is 0.775 V, and 0 [dBFS](glossary.md#dbfs) is the loudest level the codec can record.

| Into the DI box | Out of it | In the codec |
|---|---|---|
| −50 dBu, a quiet microphone signal | −30 dBu | −32 dBFS |
| −26.4 dBu, a loud voice close to an SM58 | −6.4 dBu | −8.6 dBFS |
| −17.8 dBu | +2.2 dBu (1 V) | 0 dBFS, full scale |
| −15 dBu | +5 dBu (1.4 V) | the limit of the chip |
| +4 dBu, line level | +24 dBu (12 V) | far above the limit |

The voltages are RMS, which is what a meter shows. The codec is an ES8388, and its limit is calculated from the datasheet for an input that rests at half of a 3.3 V supply.

**The loudest singing.** A loud voice close to the SM58 is about 5 dB below the point where the first op-amp (the amplifier chip of the GAIN stage) starts to distort. Very loud singing right at the grille would pass it (both calculated). Turning GAIN down doesn't help, because the limit is at the input of the op-amp and the knob changes only what comes out.

**Keep the capacitor.** For steady voltage the coil of a DI box is a piece of wire to ground. The input pin of a codec rests at a voltage of its own, and the coil would pull it down. On the ESP32 Audio Kit V2.2 a capacitor sits between the LINE IN jack and the chip, so connect to the jack side of it and never straight to the pin of the module.

## Where this comes from

All in the public [DubVoxBox](https://github.com/jakubthedeveloper/DubVoxBox) repository:

- [Analog notes](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/analog/README.md#test-input-direct-through-a-reversed-di), for the levels, the loading, the limit of the codec and the GAIN stage
- [SPEC.md](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/SPEC.md), sections 3 to 5: the signal path with both DI boxes
- [Building the device](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/building.md), for the parts and the wiring
- [Testing on the hardware](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/hardware-testing.md), for the test signal from the mixer
- Commit [3c59621](https://github.com/jakubthedeveloper/DubVoxBox/commit/3c59621), which connected the test signal from the mixer through the reversed DI box straight into LINE IN

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If your DI box works backwards now, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/12-di-box-used-backwards.md>
