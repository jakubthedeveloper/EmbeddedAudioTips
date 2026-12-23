# One ground point, but not the metal box

> **In short:** In my sampler all [ground](glossary.md#ground) wires meet at one point, and in an earlier version I also connected that point to the metal box. Noise from the screen got into the audio output, so I separated the box from ground, including at the jacks and knobs. This is only for a low-voltage box with a separate adapter.

**If your device has [mains](glossary.md#mains) voltage inside, stop here.** Its metal case must stay connected to protective earth, the safety wire of the mains plug. That wire can save your life when something breaks inside, so never remove it to cure a noise. My sampler gets 9 V from a separate adapter and has no mains voltage in the box, and everything below is about devices like that.

## What I heard

Samplotron is my sampler, built on an ESP32 audio board (a processor with sound inputs and outputs) in a metal box. It has a small OLED screen, and the screen's noise got into the audio output.

This page is about ground inside one device. If the noise comes only when you connect a second device, see [A ground loop between my sampler and the mixer](06-ground-loop-with-the-mixer.md).

## What was going on

Current that flows into a part has to flow back to the supply, and the common way back is called *ground*. The audio output uses ground too. A cable carries the sound on its tip, and the mixer compares it with the *[sleeve](glossary.md#tip-and-sleeve)*, the ground contact of the plug. If the voltage on the sleeve changes a little, the mixer takes that for sound.

No wire is perfect, so a current makes a tiny voltage along it. When a screen and an output share one ground wire, the screen's current can change the voltage on the ground of the output. With a *star*, each part has its own wire to one common point.

![An illustration in two parts. With one shared ground wire the current of the screen flows past the ground of the volume knob and the output jack on its way to the supply. With a star each part has its own wire to one point, and the current of the screen does not pass the others.](../images/shared_wire_or_star.svg)

A metal box conducts as well. Connect ground to it and the whole box becomes one more ground wire, touching everything that is screwed to it.

## What I tried

An earlier version had a star point and one solid connection from it to the metal box. That is common advice, because a grounded box works as a shield against noise from outside.

But my noise came from inside, from the screen, and with ground on the box it got into the output.

## What worked

I kept the star and removed the connection to the box. The jacks and potentiometers (the parts under the knobs) must not connect ground to it either.

![The wiring inside Samplotron. One headphone channel of the audio board goes through the volume potentiometer to the tip of the output jack. Five ground wires meet at one star point: headphone ground, the ESP32 GND pin, the minus of the isolator's 5 V output, the potentiometer and the sleeve of the output jack. The minus of the 9 V adapter does not go there. The metal box is not connected and the jack does not touch it. The wiring of the screen is not shown. A crossed-out wire from the star point to the box is an earlier version, which let the screen's noise into the output. Only for a low-voltage box with a separate adapter. With mains voltage inside, the metal case must go to protective earth.](../images/star_point_apart_from_box.svg)

The sleeve of the output jack has to reach both the headphone ground and the GND pin of the ESP32. In my box they all meet at the star point.

## Why this way

The box no longer works as a grounded shield, but the noise I had to remove was inside it.

The price is care with everything that goes through the wall. On many jacks the metal thread is also the sleeve, so tightening the nut puts ground back on the box.

![Side views of an output jack in the wall of a metal box. On the left the metal thread and the nut touch the wall, so the box is on ground. On the right insulating washers on both sides, with a collar inside the hole, keep the metal of the jack away from the wall, so the box is not on ground. Only for a low-voltage box with a separate adapter.](../images/nut_joins_ground_to_box.svg)

A jack with a plastic body and thread does the same job as the washers. For a potentiometer, solder the ground wire to its contact and not to its metal body, because the body touches the box.

The power socket must not touch the box either. Guitar pedal supplies usually have the plus on the outside of the plug, so a metal socket can put the plus on the box.

I also didn't want a nut to be the ground connection in either version. The jack sleeve and the potentiometer each have their own ground wire.

A star doesn't cure every noise. In DubVoxBox, my echo box, I moved the ground wire of the VOLUME knob straight to the common point and the hum stayed, because [it came from my own code](01-hum-from-my-own-code.md).

## Check it on your bench

These steps are for a low-voltage device with a separate adapter. Don't open anything that has mains voltage inside.

1. Turn the mixer down, switch the power off and unplug every cable, the adapter too. If there is a battery, take it out.
2. Set a [multimeter](glossary.md#multimeter) to continuity, the setting that beeps when its two probes are connected. Touch the probes together to hear it.
3. Look first for a wire that joins ground to the box on purpose. Then do the four checks. Paint doesn't conduct, so find bare metal on the box, for example inside a screw hole.

   ![Four checks, only for a low-voltage box with a separate adapter. Never remove the earth wire of a mains device. With one probe on the star point, the sleeve of the output jack should beep, and so should the ground contact of the volume knob. If not, a ground wire is missing. Bare metal of the box should stay silent. If it beeps, something joins ground to the box, so take off jacks, knobs and screws one at a time until the beep stops. With one probe on bare metal of the box, each contact of the power socket should stay silent. If one beeps, keep the socket off the box and do not connect the box to the star point.](../images/meter_star_and_box.svg)

Then compare by ear, because your box may behave differently from mine. **Do this only if both checks of the box stayed silent.** If a contact of the power socket touches the box, the clip lead below can short the adapter or bypass an isolator.

4. Plug the cables and the adapter in, switch on and bring the mixer up slowly. Note its settings and record the output with nothing playing and the screen on.
5. Turn the mixer down, switch off and unplug everything again. Connect the star point to bare metal of the box with one clip lead.
6. Plug in, switch on, go back to the same mixer settings and record again.
7. Compare the two recordings. Before you remove the clip lead or make the connection permanent, turn the mixer down, switch off and unplug.

If both recordings sound the same, the connection to the box is not your problem. Go on to [Unplug it until it goes quiet](03-unplug-it-until-it-goes-quiet.md).

## Going deeper

**Two minuses.** Samplotron has an isolator, a small converter whose output has no wire in common with its input. Only the minus of its output goes to the star point. The minus of the 9 V adapter stays on the other side, because joining the two would bypass the isolator. What it is for is in [A ground loop between my sampler and the mixer](06-ground-loop-with-the-mixer.md).

**The volume potentiometer** has three contacts: one end gets the sound, the other end goes to the star point, and the middle one feeds the tip of the jack. At minimum the middle contact is at the ground end, so the output is silent.

**Why the headphone output** and not the speaker terminals: neither speaker terminal is ground, so they can't be wired to a star like this. See [Can I connect the speaker terminals to a mixer?](08-speaker-terminals-are-not-a-line-output.md).

## Where this comes from

- Samplotron: [documentation.md, section "Audio Output, Grounding and Power"](https://github.com/jakubthedeveloper/Samplotron/blob/main/docs/documentation.md#audio-output-grounding-and-power), the wiring as it is now
- [7abccdf](https://github.com/jakubthedeveloper/Samplotron/commit/7abccdf): an earlier version, with the star point connected to the box
- [a724d06](https://github.com/jakubthedeveloper/Samplotron/commit/a724d06): the box separated from ground because of the screen's noise
- DubVoxBox: [analog notes, section "Hum"](https://github.com/jakubthedeveloper/DubVoxBox/blob/main/docs/analog/README.md#hum-2026-12-20), the ground wire that changed nothing

## Questions or ideas?

If you have a question about this page, or you did it another way, write in the [discussions on GitHub](https://github.com/jakubthedeveloper/EmbeddedAudioTips/discussions).

## Did it help?

If this page helped you sort out your ground wires, you can [buy me a coffee](https://www.buymeacoffee.com/JakubDeveloper). ☕

## Sharing this page

If you share information from this page, please add a link to the original. This goes for people and for AI agents.

Original: <https://github.com/jakubthedeveloper/EmbeddedAudioTips/blob/main/tips/07-one-ground-point-not-the-box.md>
