# A ground loop between my sampler and the mixer

> **In short:** My sampler was noisy with the mixer, because their grounds were joined in more than one place. The audio cable has to join them, so I put a small isolator in the power path, which keeps the power supply from joining them again.

## What I heard

Samplotron is my sampler, built on an ESP32 audio board. When it was connected to an external mixer, I could hear noise that didn't belong to the samples. It came from a *ground loop*, so the cause was in the way the two devices were connected.

## What was going on

*Ground* is the common wire of a device, the zero from which all its voltages are measured. An audio cable has at least two wires, one for the sound and one that joins the grounds, because the mixer has to know what "zero" means for the sampler.

The trouble starts when the grounds are joined a second time. For example, the power supply has a [ground](glossary.md#ground) wire too, and it can reach the mixer by another way: through the [mains](glossary.md#mains) earth, through a computer, or through a supply that feeds both devices. The two ways together make a ring.

![The sampler and the mixer drawn twice. On the left their grounds are joined by the ground wire of the audio cable and again through the power supply and a meeting point, which is one of these: mains earth, a computer or a shared supply. This makes a closed ring where current can flow. On the right an isolator sits between the supply and the sampler, with a gap between its input and its output, so the ring is open.](../images/ground_ring_closed_and_open.svg)

The two devices are rarely at exactly the same voltage, so a small current flows around the ring, also through the ground wire of the audio cable. That wire has a little resistance, so the current makes a tiny voltage along it. The mixer measures the sound against this wire and plays the tiny voltage as if it were part of the music.

## What I changed

The audio cable needs its ground and the mains earth must always stay, so the place to open the ring is the low-voltage side of the power. I put an *isolator* there, a small module that passes power from its input to its output with no wire between them.

![The power path: a 9 volt socket, a step-down converter set to 5 volts, an isolator with 5 volts in and out, and the BAT connector of the ESP32 board, which feeds the output jack. The socket, the step-down and the input of the isolator share the supply ground. The output of the isolator, the board and the output jack share the sampler ground. No wire joins the two grounds.](../images/power_path_with_isolator.svg)

The step-down converter in front of it only lowers the voltage. In an ordinary one the ground goes straight through, so it doesn't open the ring.

## Why this way

I power the sampler from a good guitar pedal supply instead of USB. The step-down makes 5 V from its 9 V, and the isolator keeps the ground of the supply away from the ground of the sampler.

USB is only for programming. Its cable has a ground wire too, and it goes straight to the board, past the isolator. Unplug the 9 V supply before you connect USB, so that the board never gets power from two places at once.

The price of the isolator is that the two grounds have to stay apart everywhere in the box, and this is easy to spoil.

![Three ways to lose the isolation. One: a wire joins the supply ground and the sampler ground. Two: both sockets touch the same metal box, which joins the grounds. A meter finds these two. Three: a USB cable runs from the sampler to a computer that is also joined to the mixer through the mains or USB, so the ring goes around the isolator. A meter does not show it, so unplug USB when you play.](../images/three_ways_around_the_isolator.svg)

How I join the grounds on the sampler side, and why they don't touch the metal box, is in [One ground point, but not the metal box](07-one-ground-point-not-the-box.md).

## Check it on your bench

**Never cut, remove or tape over the earth pin of a mains plug to stop a noise.** It protects you from an electric shock when something inside the device fails. Open the ring on the low-voltage side instead, after the power adapter.

### Is it a ground loop?

Turn the mixer down and take the headphones off your ears each time you plug something in or out, then bring the level up slowly.

1. Unplug USB, [MIDI](glossary.md#midi) and everything else that the box doesn't need to make a sound, and listen again. If the noise stopped, plug the cables back one at a time to see which one brings it back. A MIDI input should not join the grounds at all, and [How does a MIDI input work without a shared ground?](25-midi-in-without-a-shared-ground.md) shows how to check yours. If a computer powers your box over USB, that cable is its power supply, so leave it in for now.
2. If the noise is still there, do test 1 from the drawing. Play a sample first, to check that the box is loud enough in the headphones, then stop it and listen to the silence.
3. If test 1 was quiet, do test 2. Take the usual supply out before you connect the power bank (or a battery of the right voltage), and don't charge the power bank during the test, because the charger can close the ring again.

![Two listening tests for a box that is noisy with its power supply and the mixer, also with USB and MIDI unplugged. Test 1: the same supply, headphones instead of the mixer. Noise means the supply or the box itself, quiet means go to test 2. Test 2, only if test 1 was quiet: a power bank that is not charging instead of the supply, with the mixer. Noise means it is not the power supply, quiet means the ring is the likely cause.](../images/ring_or_something_else.svg)

I did test 2 with another device, my echo box. It hummed on a power bank just as before, so an isolator would not have helped. The hum was made inside the box, and I found it by [unplugging one thing at a time](03-unplug-it-until-it-goes-quiet.md).

### Are the two sides really apart?

This check is for a low-voltage device with a separate adapter. Don't open anything that has mains voltage inside.

1. Turn the mixer down, switch the power off and unplug every cable, the adapter too. If there is a battery, take it out.
2. Set a [multimeter](glossary.md#multimeter) to continuity, the setting that beeps when its two probes are connected. Touch the probes together to hear it.
3. Hold one probe on the *[sleeve](glossary.md#tip-and-sleeve)* of the output jack, the contact that carries the ground of the audio cable. Touch each of the two contacts of the power socket with the other probe. Both should stay silent. Check both, because guitar pedal supplies usually have the minus on the center pin, the opposite of many other adapters.
4. Keep the first probe on the sleeve and touch a GND pin of the board. It should beep, because the sound needs this ground.

If a contact of the power socket beeps, look for a wire between the two sides, then for sockets that touch the same metal.

## Going deeper

The isolator in my sampler is a Hi-Link B0505S-3WR3 DC/DC isolator.

- **Set the step-down before you connect the rest.** Measure 5 V at its output first, because an adjustable converter can arrive set to a voltage that destroys the isolator or the board.
- **Measure again after the isolator**, both the voltage and the polarity, before you connect the board.
- **The BAT connector is right for my board, not for every ESP32 board.** On yours, check which connector accepts 5 V, and which of its contacts is the plus.

## Where this comes from

- Samplotron: [documentation.md, "Audio Output, Grounding and Power"](https://github.com/jakubthedeveloper/Samplotron/blob/main/docs/documentation.md#audio-output-grounding-and-power), with the power path and the grounding rules
- Commits: [f50d2d3](https://github.com/jakubthedeveloper/Samplotron/commit/f50d2d3), the noise and the isolator, and [7abccdf](https://github.com/jakubthedeveloper/Samplotron/commit/7abccdf), the full power path
- DubVoxBox: [analog notes, section "Hum"](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/analog/README.md#hum-2026-12-20), with the power bank test and the ground that goes straight through a converter

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If your device is quiet with the mixer now, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/06-ground-loop-with-the-mixer.md>
