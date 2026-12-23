"""What has to fit into the 10 ms between two readings of the knobs, on one core and on two.

DubVoxBox: the reading took 2.7 to 3.1 ms (tasks/D06-controls-and-the-box.md), and the slowest block of each half
second usually needs 92 % of its time (tasks/D09-steady-cpu-load.md).
"""

from sketch import FILLS, INK, KINDS, SOFT, Drawing

ROUND = 10.0  # ms from one reading to the next
READING = 3.0
SOUND = 0.92 * ROUND
LEFT, SCALE = 150, 56  # pixels, pixels per ms


def x(ms):
    return LEFT + ms * SCALE


def strip(d, y, start, end, label, kind):
    d.parts.append(
        f'<rect x="{x(start):.1f}" y="{y}" width="{(end - start) * SCALE:.1f}" height="42" rx="5" '
        f'fill="{FILLS[kind]}" stroke="{KINDS[kind][0]}" stroke-width="1.5"/>'
    )
    d.text((x(start) + x(end)) / 2, y + 27, label, size=15, anchor="middle")


def draw():
    late = READING + SOUND - ROUND
    d = Drawing(
        900, 440, "What if the core that makes the echo also reads the knobs?",
        f"Bars of the work that has to fit into 10 milliseconds, the time from one reading of the knobs to the next. On one core the "
        f"knobs take 3 milliseconds and the sound {SOUND:.1f}, together {READING + SOUND:.1f}. That is {late:.1f} milliseconds too much "
        "in every round, so gaps in the sound keep coming back. On two cores, core 1 makes the sound in "
        f"{SOUND:.1f} milliseconds and core 0 reads the knobs in 3 at the same time, so both fit. Calculated from times "
        "measured in DubVoxBox, with the slow blocks that usually need 92 percent of their time.",
    )
    line = x(ROUND)
    d.wire((line, 88), (line, 344), kind="power")
    d.text(line, 78, "the next reading starts", anchor="middle", color=INK)
    d.text(24, 96, "One core does both", size=16, bold=True)
    d.text(24, 137, "both jobs", color=SOFT)
    strip(d, 110, 0, READING, "knobs, 3 ms", "digital")
    strip(d, 110, READING, READING + SOUND, f"sound, {SOUND:.1f} ms", "analog")
    d.text(24, 178, f"{late:.1f} ms too much in every round of 10 ms, so gaps in the sound keep coming back.", size=15)
    d.text(24, 230, "Two cores: this is how my box works", size=16, bold=True)
    d.text(24, 271, "core 1: sound", color=SOFT)
    strip(d, 244, 0, SOUND, f"sound, {SOUND:.1f} ms", "analog")
    d.text(24, 323, "core 0: knobs", color=SOFT)
    strip(d, 296, 0, READING, "knobs, 3 ms", "digital")
    d.text(x(READING) + 14, 323, "rests until the next reading", color=SOFT)
    for ms in range(0, 13, 2):
        d.text(x(ms), 366, f"{ms}", anchor="middle", color=SOFT)
    d.text(24, 366, "milliseconds", color=SOFT)
    d.text(24, 402, "Calculated from times measured in DubVoxBox. The sound is made in small blocks, drawn here as one bar.", color=SOFT)
    d.text(24, 422, "The slow blocks usually need 92 % of their time, and the bar counts with them.", color=SOFT)
    return d
