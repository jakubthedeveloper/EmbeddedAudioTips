"""The same tone while a volume knob is turned: the value in stairs, and the value gliding.

Calculated. The formulas are those of DubVoxBox: lib/fx_core/src/dsp/smoother.cpp (the glide) and
lib/fx_core/src/controls/knob_conditioner.cpp (the knob filter, here without its dead zone). The other
zipper diagrams use them from here.
"""

import math

from sketch import GLOW, INK, SOFT, Drawing

FS = 44100
READING_MS = 10  # DubVoxBox reads its knobs this often
GLIDE_MS = 50  # SEND, FEEDBACK, LEVEL and TONE
KNOB_FILTER_MS = 160
# One stage is within 1 % after ln(100) of its time constants, two in a row after 6.638.
TIME_CONSTANTS = {1: math.log(100), 2: 6.63835207}


def glide(targets, ms, stages, start=0.0):
    """The value on every sample, for a target on every sample."""
    keep = math.exp(-TIME_CONSTANTS[stages] / (ms * FS / 1000))
    first = second = start
    values = []
    for target in targets:
        first = target + keep * (first - target)
        second = first + keep * (second - first)
        values.append(first if stages == 1 else second)
    return values


def knob_filter(positions):
    """The value after each reading."""
    keep = math.exp(-math.log(100) * READING_MS / KNOB_FILTER_MS)
    value, values = positions[0], []
    for position in positions:
        value = position + keep * (value - position)
        values.append(value)
    return values


def every_sample(readings):
    """Each reading holds until the next one."""
    return [reading for reading in readings for _ in range(FS * READING_MS // 1000)]


def held(readings):
    """The same as points of a line."""
    return [point for n, v in enumerate(readings) for point in ((n * READING_MS, v), ((n + 1) * READING_MS, v))]


LONG_MS, LOW, HIGH = 80, 0.15, 1.0
TURN = (10, 70)  # from the first to the last reading that moves
TONE_HZ = 250  # at each reading the wave is at a top or a bottom, so the jump shows


def draw():
    readings = [
        LOW + (HIGH - LOW) * min(1, max(0, (n * READING_MS - TURN[0] + READING_MS) / (TURN[1] - TURN[0] + READING_MS)))
        for n in range(LONG_MS // READING_MS)
    ]
    stairs = every_sample(readings)
    smooth = glide(stairs, GLIDE_MS, 2, start=LOW)
    d = Drawing(
        900, 500,
        "The same turn of a volume knob, in stairs and as a glide",
        "Two columns, each with the volume above and the wave of a steady tone below, over 80 ms of a very fast turn. "
        "Left: the volume takes each new reading of the knob as it is, one every 10 ms. It goes up in stairs, and the "
        "wave jumps at each of the seven stairs, a small click each time. A thin dashed line in both volume charts is your "
        "hand, which moves evenly. Right: the volume glides to each reading, a "
        "little on every sample. It goes up in a smooth line, a bit later, and the wave grows without a jump. "
        "Calculated, with a tone of 250 Hz.",
    )
    columns = (
        (60, 430, "Straight from the knob", stairs, True),
        (500, 870, "With a glide", smooth, False),
    )
    for left, right, name, values, jumps in columns:
        d.text(left, 74, name, size=16, bold=True)
        volume = d.chart(left, 112, right, 212, (0, LONG_MS), (0, 1.05))
        wave = d.chart(left, 272, right, 412, (0, LONG_MS), (-1.05, 1.05))
        d.text(left, 256, "the sound", color=SOFT)
        if jumps:
            for ms in range(TURN[0], TURN[1] + 1, READING_MS):
                x = wave.x(ms)
                for c in (volume, wave):
                    d.parts.append(f'<rect x="{x - 5:g}" y="{c.top}" width="10" height="{c.bottom - c.top}" fill="{GLOW}"/>')
        volume.y_axis({0: "0", 0.5: "½", 1: "1"}, "volume")
        times = [n * 1000 / FS for n in range(len(values))]
        volume.curve(held(readings) if jumps else list(zip(times, values))[::4], kind="analog")
        d.parts.append(f'<path d="M{volume.x(0):g},{volume.y(LOW):g}L{volume.x(TURN[1]):g},{volume.y(HIGH):g}" '
                       f'stroke="{SOFT}" stroke-width="1.5" stroke-dasharray="5 4"/>')
        d.text(volume.x(33), volume.y(0.7), "your hand", anchor="end")
        wave.x_axis({0: "0", 20: "20", 40: "40", 60: "60", 80: "80 ms"})
        wave.curve([(t, v * math.cos(2 * math.pi * TONE_HZ * t / 1000)) for t, v in zip(times, values)][::2], kind="plain")
    d.text(60, 456, "Light blue bands: a new reading, the wave jumps.", color=INK)
    d.text(500, 456, "The volume comes a bit later, but nothing jumps.", color=INK)
    d.text(24, 484, "Calculated: a very fast turn, a reading every 10 ms, a tone of 250 Hz, a glide of 50 ms.", color=SOFT)
    return d
