# How does my box know that no pedal is plugged in?

> **In short:** It doesn't have to know. An expression pedal is often just a [resistor](glossary.md#resistor) that changes when you move your foot, and one more resistor in the box, a *pull-up*, turns it into a voltage. With nothing plugged in the pull-up lifts the input all the way up, which the program reads as a pedal with the toe pressed down. The echo then works at full strength, as if there were no pedal input at all.

## The question

DubVoxBox is my delay and reverb box for voice and melodica. The SEND knob sets how much of the voice goes into the echo, and an expression pedal does the same with the foot. With the toe down the echo gets as much as SEND allows. With the heel down it gets nothing new, and the repeats that are already there play on and die out.

I wanted the box to do as much without the pedal as with it. So what should the program see when the jack is empty? My first plan was a jack with an extra contact, which closes when you pull the plug out and gives the input its full voltage. In the end one resistor does this, and the extra contacts stay unconnected.

## What was going on

My pedal is an M-Audio EX-P. Between two contacts of its plug, the *tip* (the end) and the *sleeve* (the long part next to the cable), it works as a resistor: small with the heel down, large with the toe down.

The box can't read a resistor directly. It has a *converter*, a chip that turns a voltage into a number from 0 to 255, so the pedal needs something to work against. That is the pull-up, a resistor from 3.3 V to the tip.

![Circuit. 3.3 volts, from the converter's own supply, goes through the pull-up, 3.9 kilohms, to a point that is joined to the tip of the jack. From there 620 ohms go to the input of the converter, an ADS7830, and 100 nanofarads go from that input to ground. The sleeve of the jack goes to ground. The pedal, a variable resistor, is plugged in between tip and sleeve: 1 kilohm with the heel down and 12 kilohms with the toe down, measured on the plug of an M-Audio EX-P with its switch on M-Audio and its sensitivity knob at minimum. Other pedals can differ. The jack's extra contacts, which close when it is empty, stay free. Never connect 3.3 volts to the jack without a resistor, never use 5 volts for the pull-up, and use the jack only for a pedal without its own power.](../images/pedal_jack_circuit.svg)

My jack has two contacts for the plug, tip and sleeve, and the two extra ones that close when it is empty. The pedal's plug has a third contact, the *ring*, between the other two, and this circuit doesn't use it.

Think of the pull-up as a weak spring that pulls the voltage up, while the pedal pulls it down to [ground](glossary.md#ground). With the heel down the pedal pulls hard and the voltage is low. With the toe down it pulls less and the voltage rises. With no pedal nothing pulls down, so the spring wins and the voltage goes all the way up.

## What worked

An empty jack reads 255, above anything the pedal can give. The program treats every reading above the toe as the toe, so there is nothing to detect.

![Chart of the value for the echo against the reading of the converter, 0 to 255. Heel down reads 75 and gives 0, no new echo. Toe down reads 196 and gives 1, full. In between the value rises in a straight line, which starts and ends a few steps inside the pedal's travel. Above it the value stays at 1. An empty jack reads 255, so it gives 1 as well. The three readings are measured in my box with an M-Audio EX-P, sensitivity knob at minimum. The line is what the program calculates.](../images/pedal_reading_to_value.svg)

The finished value was checked on the box too: 0 at the heel, 1 at the toe and 1 with the jack empty. By ear the pedal works very well.

The two ends come from readings in the finished box, not from the calculation, which gave 52 for the heel instead of 75. In your notes, [mark which number is which](44-measured-calculated-or-guessed.md). With 52 in the program, about 16 % of what SEND allows would still go into the echo with the heel all the way down (calculated). I also set both ends a few steps inside the travel, so the pedal always reaches a clean 0 and 1.

## Why this way

The empty jack has to fall to one side, and the two sides are not equal.

![Two rows for a box with no pedal plugged in. SEND is the knob that sets how much of the voice goes into the echo. In my box the pull-up lifts the empty tip, the converter reads 255, the pedal value is 1, and the echo gets SEND times 1, never more than the knob allows, so the echo works. In the second row, which was not built, the jack's extra contact joins the empty tip to ground, the converter reads 0, the pedal value is 0, and the echo gets nothing, so SEND does nothing. The direct voice and the reverb don't depend on the pedal.](../images/pedal_missing_echo_or_not.svg)

If I left the pedal at home and the box read that as "heel down", I would turn SEND and hear no echo, and it would look like a broken box.

"Full" is a good default here because SEND stands behind it. If the cable falls out in the middle of a song, the echo can come up to the level of the knob, but not above it. If your pedal controls the volume of everything, or the feedback, there may be no such knob. Then ask first what should happen when somebody trips over the cable.

### What it costs

- The program can't tell an empty jack from the toe by the finished value. If you ever need to know, look at the raw reading. In my box a limit of about 225 separates them (calculated from the readings above).
- A broken wire in the cable looks like the toe. The echo stays on and the pedal does nothing.
- The pedal is quicker near the heel. If its resistance grows evenly, half of the way already gives about 0.78 and not 0.5 (calculated).

## What can go wrong

**Never bring 3.3 V to a contact of the jack without a resistor.** Some boxes give the pedal a voltage on the ring. A plug with only two contacts, such as a guitar cable, joins the ring to the sleeve, and without a resistor that is a short circuit from 3.3 V to ground. In my circuit the only way from 3.3 V to the jack goes through the pull-up. If the tip touches ground while the plug slides in, or in a bad cable, less than 1 mA flows (calculated), and the program sees the heel for a moment.

**Take the voltage for the pull-up from the converter's own supply, 3.3 V in my box.** With 5 V there, an empty jack would put 5 V on the input of a 3.3 V chip.

**Plug in only a pedal without its own power.** The jack looks like any other, so write "pedal" next to it. The 620 Ω resistor makes the current from outside smaller, but it doesn't make the output of an amplifier or a synth safe. What a real protection looks like is in [How do I protect an input without spoiling the sound?](13-protecting-an-input.md)

**Leave the jack's extra contacts free.** On an audio input the contact at the tip often goes to ground, to keep an empty input silent. Here it would switch the echo off, as in the second row above.

## Check it on your bench

### The pedal alone

Nothing is connected to the box yet. You need a [multimeter](glossary.md#multimeter) set to resistance.

![Two plugs, one above the other. The upper one has three contacts: the tip at the end, a short ring, and the long sleeve next to the cable. The probes of the meter, set to resistance, go on the tip and the sleeve. The lower one has two contacts, and its sleeve also covers the place of the ring. In a jack with three contacts it joins the ring to the sleeve, which is ground. Measure the pedal while it is not connected to anything.](../images/pedal_plug_contacts.svg)

1. Hold the probes on the tip and the sleeve of the pedal's plug, move the pedal slowly from heel to toe and write down both ends. If the pedal has a knob for sensitivity or range, measure with it at both ends and keep the setting where the toe is the most times larger than the heel. On mine that is the minimum, 1 to 12 kΩ. At maximum it is about 51 to 64 kΩ, and the whole travel would be three steps of the converter (calculated).
2. If the resistance rises towards the toe, the pedal can work this way. Take a pull-up of about a third of the resistance at the toe. My 3.9 kΩ is for 12 kΩ, and there is more in [Choosing the pull-up](#choosing-the-pull-up).
3. If the plug has three contacts, join its ring to its sleeve with a piece of wire and measure again, because a two-contact cable does the same, and so do some jacks. If the resistance now rises and then falls, use a jack and a cable with three contacts and leave the ring free.
4. If the resistance between tip and sleeve doesn't change, try the ring and the sleeve. Pedals are wired in different ways, and some have a switch for it. On the EX-P, "M-Audio" uses the tip and "Other" uses the ring. If yours has no such switch, use a jack and a cable with three contacts and connect the jack's ring in place of the tip. Leave the tip free.
5. If the resistance falls towards the toe, everything works backwards, and an empty jack would read as the heel. Look for a switch on the pedal that turns it around. If it has none, swap the two ends in the program and treat a reading well above the heel as an empty jack, so that it gives 1. I haven't built this version.

### The box

1. Unplug the box, USB too, and leave the jack empty. Measure the resistance from the jack's tip to its sleeve. It should not be close to zero. If it is, look for a short or an extra contact that goes to ground.
2. Measure from the 3.3 V wire to the tip. It should be about the value of your pull-up. Close to zero means that something goes around the resistor, so don't switch on. No connection at all means a bad joint.
3. Turn the mixer down, plug the power in and switch on. Measure the voltage from the tip to the sleeve with the jack still empty. It should be about the same as the converter's supply, and never more.
4. Let the program print the raw reading. Write it down for the empty jack, then plug the pedal in and write it down for the heel and the toe. Put the two ends in the program a few steps inside what you read.
5. Print the finished value. It should be exactly 0 at the heel, and exactly 1 at the toe and with the jack empty.

**If your pedal controls volume, gain or feedback, don't do the next step with the mixer up.** An empty jack means full, and it can get very loud.

6. On an echo like mine, turn FEEDBACK low, SEND and the level of the repeats to the middle, and bring the mixer up a little. Sing with the heel down and pull the plug out. The echo should come back, as loud as SEND says.

| What you read | What to check |
|---|---|
| 255 all the time, pedal plugged in | The cable, and whether the plug is all the way in. Then the pedal's switch: it may work on the ring and not on the tip, see step 4 for the pedal alone. |
| A little under 255, and it hardly moves | The pedal's sensitivity knob, or a pull-up that is too small for this pedal, see [Choosing the pull-up](#choosing-the-pull-up). |
| A steady number somewhere else | The pedal changes on the ring and not on the tip. See step 4 for the pedal alone. |
| Rises and then falls while the pedal goes one way | The jack or the cable joins the ring to the sleeve. See step 3 for the pedal alone. |
| About 0 all the time | A short from the tip to ground, or, if it happens only with the pedal plugged in, a missing pull-up. |
| Wanders with the jack empty | The pull-up is missing or has no 3.3 V. |

If the value is right but trembles while your foot is still, see [Knobs that stand still](20-knobs-that-stand-still.md). My pedal goes through the same filter and dead zone as the knobs.

## Going deeper

### Choosing the pull-up

The widest travel comes from the square root of the two ends multiplied. For my pedal that is √(1 kΩ × 12 kΩ) ≈ 3.5 kΩ, and 3.9 kΩ is close enough. If the heel goes down to almost zero, this rule gives a uselessly small resistor. Take about a third of the resistance at the toe instead, which puts the toe at about three quarters of the scale.

![Four bars on the converter's scale from 0 to 255 show the readings from heel to toe with different pull-ups. 390 ohms: 206 to 248, 42 steps. 3.9 kilohms, mine: 75 to 196, 121 steps. 10 kilohms: 36 to 144, 108 steps. 39 kilohms: 10 to 64, 54 steps. An empty jack reads 255 with each of them. With no pull-up the pedal reads about 0 all the way and an empty jack wanders. The 3.9 kilohm bar is measured with an M-Audio EX-P, sensitivity knob at minimum. The rest is calculated from it.](../images/pedal_pull_up_values.svg)

None of these values damages anything, they only change how many steps the pedal has. Even with 390 Ω a short to ground takes 8.5 mA (calculated).

### The reading

The pull-up and the pedal are a [voltage divider](glossary.md#voltage-divider):

```text
reading = 255 × pedal / (pedal + pull-up)

heel    255 ×  1 / ( 1 + 3.9) =  52      measured in the box:  75
toe     255 × 12 / (12 + 3.9) = 192      measured in the box: 196
```

With another converter, write its highest number in place of 255.

Counted back from 75 and 196, the pedal is about 1.6 kΩ and 13 kΩ in my jack, a little more than on the free plug.

620 Ω and 100 nF are a filter against fast noise, like the one on the knobs. Together with the pull-up and the pedal they need at most about 0.4 ms (the time constant, calculated), and the program reads the pedal every 10 ms.

### The program

This is written shorter than in the project and without the filter:

```cpp
constexpr float HEEL = 78, TOE = 192;    // measured 75 and 196
float pedal = std::clamp((reading - HEEL) / (TOE - HEEL), 0.0f, 1.0f);
float send = pedal * knob;               // knob: how much SEND allows
```

`std::clamp` is what makes the empty jack work, because it turns everything above the toe into 1. With the dead zone from the page about knobs, use `(held - 79) / 112` in place of `(held - 1) / 253`.

The project's tests feed the measured readings, one step up and down for the heel and the toe, to the same code on a computer. The heel gives exactly 0, and the toe and the empty jack exactly 1.

## Where this comes from

- DubVoxBox: [docs/analog/README.md, "Pedal input"](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/analog/README.md#pedal-input-decided-2026-12-22), the circuit, the calculation and the readings
- DubVoxBox: [SPEC.md](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/SPEC.md), sections 2 and 4, what the box does without the pedal, and [the guide to the delay](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/guide/delay.md#the-pedal), with a picture of the echo fading as the heel goes down
- DubVoxBox: [`fx_config.h`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/lib/fx_core/src/fx_config.h), the two ends, and [`knob_conditioner.cpp`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/lib/fx_core/src/controls/knob_conditioner.cpp), the code
- DubVoxBox: [`test_panel_reader.cpp`](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/test/test_controls/test_panel_reader.cpp), the tests
- DubVoxBox: commits [4a0b7cd](https://github.com/jakubthedeveloper/DubVoxBox/commit/4a0b7cd), the circuit, [931d66f](https://github.com/jakubthedeveloper/DubVoxBox/commit/931d66f) and [18acd02](https://github.com/jakubthedeveloper/DubVoxBox/commit/18acd02), the readings, and [38749f3](https://github.com/jakubthedeveloper/DubVoxBox/commit/38749f3), the pedal in the program

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If your box works with the pedal and without it now, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/21-expression-pedal.md>
