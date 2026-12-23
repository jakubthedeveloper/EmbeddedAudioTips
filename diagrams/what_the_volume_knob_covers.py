"""What the VOLUME knob of DubVoxBox can and can't turn down, from its docs/analog/README.md."""

from sketch import GLOW, SOFT, Drawing


def bracket(d, left, right, y):
    d.wire((left, y - 12), (left, y), (right, y), (right, y - 12))


def draw():
    d = Drawing(
        940, 440,
        "What the volume knob can turn down, and what it can't",
        "The end of the chain in DubVoxBox. The voice comes from GAIN, the echo and reverb from the codec, SUM adds them, then come the VOLUME "
        "knob, the output op-amp, a cable with a DI box, and the mixer with the speakers. Everything before the knob gets quieter "
        "together with the music: the noise of the codec, GAIN and SUM, and hum that comes in with the echo and reverb. Tops that were cut off before the knob stay "
        "flat. The knob does not touch what is added after it: the noise of the output op-amp, a thump at switch-on if there is "
        "one, hum picked up by the cable, and the noise of the mixer and the speaker amplifier. Turn the mixer down before you switch the box on.",
    )
    y = 135
    d.parts.append(f'<rect x="352" y="60" width="116" height="150" rx="10" fill="{GLOW}"/>')
    d.box(90, 95, 130, 54, "Voice", "after GAIN", kind="analog")
    d.box(90, 175, 130, 54, "Echo, reverb", "from the codec", kind="digital")
    d.box(275, y, 100, 54, "SUM", "op-amp", kind="analog")
    d.box(410, y, 96, 54, "VOLUME", "knob", kind="analog")
    d.box(548, y, 100, 54, "OUTPUT", "op-amp", kind="analog")
    d.box(685, y, 94, 54, "Cable", "and DI box")
    d.box(842, y, 140, 54, "Mixer", "and speakers")
    d.wire((155, 95), (195, 95), (195, y - 10), (225, y - 10), kind="analog", arrow=True)
    d.wire((155, 175), (195, 175), (195, y + 10), (225, y + 10), kind="analog", arrow=True)
    for a, b in ((325, 362), (458, 498), (598, 638), (732, 772)):
        d.wire((a, y), (b, y), kind="analog", arrow=True)
    bracket(d, 25, 340, 238)
    d.text(25, 264, "Goes down with the music", size=15, bold=True)
    d.text(25, 288, "noise of the codec, GAIN and SUM\nhum that comes in with the echo and reverb")
    d.text(25, 340, "Gets quieter, but stays distorted", size=15, bold=True)
    d.text(25, 364, "tops that were cut off here")
    bracket(d, 480, 912, 238)
    d.text(480, 264, "The knob doesn't touch it", size=15, bold=True)
    d.text(480, 288, "noise of the output op-amp\na thump at switch-on, if there is one\nhum picked up by the cable\nnoise of the mixer and the speaker amplifier")
    d.text(25, 416, "Mixer down before you switch the box on.", size=15, bold=True)
    d.text(480, 416, "The chain of my echo box. Not a schematic.", color=SOFT)
    return d
