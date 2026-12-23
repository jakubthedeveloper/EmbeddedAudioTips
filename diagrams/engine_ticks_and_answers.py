"""MIDI ticks at 120 BPM, sent by the job that also waits for the car, and by a job of their own. Calculated.

36 ms for one answer: measured in the car. 24 ticks for one beat: MIDI specification.
"""

import math

from sketch import FILLS, KINDS, RULE, SOFT, Drawing

LEFT, PX = 190, 3.05
ANSWER, TICK = 36, 60000 / 120 / 24


def draw():
    d = Drawing(
        900, 400,
        "The ticks can't wait for the car",
        "Three rows over 216 milliseconds. Row 1: the answers of the car come every 36 milliseconds. Row 2, one job for everything: a "
        "tick can go out only after an answer, so the ticks come at 0, 36, 72, 72, 108, 108, 144, 180, 180, 216 and 216 "
        "milliseconds, some alone and some two at once. Row 3, the clock has a job of its own: a tick comes every 20.8 milliseconds, always the same. "
        "At 120 BPM. The 36 milliseconds were measured in the car, the ticks are calculated.",
    )
    for n in range(7):
        x = LEFT + n * ANSWER * PX
        line = "84V224M{0:g},246V336" if n in (2, 3, 5, 6) else "84V336"  # room for "two at once"
        d.parts.append(f'<path d="M{x:g},{line.format(x)}" stroke="{RULE}" stroke-width="1.5"/>')
        d.text(x, 358, f"{n * ANSWER}", anchor="middle", color=SOFT)
    d.text(LEFT + 216 * PX, 382, "milliseconds", anchor="end", color=SOFT)
    d.text(24, 112, "Answers\nof the car", size=15, bold=True)
    for n in range(6):
        x = LEFT + n * ANSWER * PX
        d.parts.append(
            f'<rect x="{x + 3:g}" y="96" width="{ANSWER * PX - 6:g}" height="34" rx="6" fill="{FILLS["digital"]}" '
            f'stroke="{KINDS["digital"][0]}" stroke-width="1.5"/>'
        )
        d.text(x + ANSWER * PX / 2, 118, "waiting", anchor="middle")
    d.text(24, 190, "Ticks, one job\nfor everything", size=15, bold=True)
    late = [math.ceil(n * TICK / ANSWER - 1e-9) * ANSWER for n in range(11)]
    for at in sorted(set(late)):
        count = late.count(at)
        for k in range(count):
            _tick(d, LEFT + at * PX + (k - (count - 1) / 2) * 11, 200, "digital")
        if count > 1:
            d.text(LEFT + at * PX, 238, "two at once", anchor="middle", color=SOFT)
    d.text(24, 280, "Ticks, the clock\nhas its own job", size=15, bold=True)
    for n in range(11):
        _tick(d, LEFT + n * TICK * PX, 290, "analog")
    d.text(LEFT + 90 * PX, 328, "20.8 ms apart", anchor="middle", color=SOFT)
    d.text(24, 382, "120 BPM. The 36 ms were measured in the car, the ticks are calculated.", color=SOFT)
    return d


def _tick(d, x, y, kind):
    d.parts.append(
        f'<rect x="{x - 4:g}" y="{y - 22:g}" width="8" height="44" rx="3" fill="{FILLS[kind]}" '
        f'stroke="{KINDS[kind][0]}" stroke-width="1.5"/>'
    )
