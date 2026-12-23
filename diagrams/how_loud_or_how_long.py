"""Three waves of the same height and three ways to decide if they are a hit. Calculated with example waves.

The rules are the three versions of the RudeBox hit detector: commit 245713c, commit a67f102 and the one in use,
src/hit_detector.cpp with the numbers from include/app_config.h. The spike and the jump follow the project's own tests.
"""

import math

from sketch import FILLS, GLOW, INK, KINDS, PANEL, RULE, SILVER, SOFT, Drawing

RATE = 44100
START, FOLLOW, WINDOW, HALF = 180, 100, 128, 64
MIN_ACTIVE, MIN_TAIL_ACTIVE, TAIL_RATIO = 48, 16, 0.20
OLD_START, OLD_WINDOW = 120, 8
LEAD = 14  # samples drawn before the wave starts
LENGTH = 160


def spike(count=LENGTH):
    return [1000 if n == LEAD else 0 for n in range(count)]


def jump(count=LENGTH):
    return [0 if n < LEAD else 1000 if n == LEAD else 150 for n in range(count)]


def hit(count=LENGTH, height=1000, hertz=500, fade_ms=12):
    """A trembling that fades, scaled so that its highest number is the height."""
    wave = [0.0] * LEAD + [
        math.exp(-n / RATE * 1000 / fade_ms) * math.sin(2 * math.pi * hertz * n / RATE) for n in range(count - LEAD)
    ]
    top = max(abs(value) for value in wave)
    return [int(height * value / top) for value in wave]


def first_window(wave, length=WINDOW):
    """The sizes of the numbers from the first one that is big enough, or nothing."""
    for n, value in enumerate(wave):
        if abs(value) >= START:
            return n, [abs(v) for v in wave[n:n + length]]
    return None, []


def measure(window):
    tail = window[HALF:]
    return {
        "highest": max(window),
        "active": sum(v >= FOLLOW for v in window),
        "tail highest": max(tail),
        "tail active": sum(v >= FOLLOW for v in tail),
    }


def lasts(window):
    """The rule in use."""
    m = measure(window)
    return (m["active"] >= MIN_ACTIVE and m["tail active"] >= MIN_TAIL_ACTIVE
            and m["tail highest"] >= m["highest"] * TAIL_RATIO)


def verdicts(wave):
    short = first_window(wave, OLD_WINDOW)[1]
    return (
        max(abs(v) for v in wave) >= OLD_START,
        bool(short) and all(v >= FOLLOW for v in short),
        lasts(first_window(wave)[1]),
    )


def rect(d, x, y, width, height, fill, stroke="none", rx=0):
    d.parts.append(f'<rect x="{x:g}" y="{y:g}" width="{width:g}" height="{height:g}" rx="{rx}" fill="{fill}" '
                   f'stroke="{stroke}" stroke-width="2"/>')


def draw():
    d = Drawing(
        900, 560,
        "Equally high, but only one of them lasts",
        "Three example waves with the same highest number, 1000. The spike is one number high and then zero. The jump "
        "falls at once to 150 and stays there. The hit trembles and fades slowly. Below, what three rules decide. "
        "Rule 1, is the highest number 120 or more: the spike, the jump and the hit all play a drum. Rule 2, do "
        "8 numbers in a row, 0.18 milliseconds, stay at 100 or more: the spike is silent, the jump and the hit play. "
        "Rule 3, the one in use, watches 128 numbers, 2.9 milliseconds, and wants a strong second half: only the hit plays. "
        "The waves are examples, not recordings. The decisions are calculated with the rules of the RudeBox program.",
    )
    columns = ((210, "A spike", spike()), (442, "A jump", jump()), (674, "A hit", hit()))
    ms = 1000 / RATE
    for left, name, wave in columns:
        c = d.chart(left, 82, left + 206, 270, (-LEAD * ms, (LENGTH - LEAD) * ms), (-1100, 1100))
        start = first_window(wave)[0] - LEAD
        rect(d, c.x(start * ms), c.top, c.x((start + WINDOW) * ms) - c.x(start * ms), c.bottom - c.top, SILVER)
        rect(d, c.x(start * ms), c.top, c.x((start + OLD_WINDOW) * ms) - c.x(start * ms), c.bottom - c.top, GLOW)
        d.text(left, 72, name, size=16, bold=True)
        d.parts.append(f'<path d="M{c.left:g},{c.y(0):g}H{c.right:g}" stroke="{RULE}" stroke-width="1.5"/>')
        if name == "A spike":
            d.text(c.left - 9, c.y(1000) + 5, "1000", anchor="end", color=SOFT)
            d.text(c.left - 9, c.y(0) + 5, "0", anchor="end", color=SOFT)
        c.curve([((n - LEAD) * ms, value) for n, value in enumerate(wave)])
    d.text(24, 220, "Blue: the first 8\nnumbers, 0.18 ms.\nBlue and gray: 128\nnumbers, 2.9 ms.", color=SOFT)

    rules = (
        ("1. How loud?", "the highest number\nis 120 or more"),
        ("2. Longer than a spike?", "8 numbers in a row\nstay at 100 or more"),
        ("3. Does it last?", "128 numbers, with a\nstrong second half"),
    )
    results = [verdicts(wave) for _, _, wave in columns]
    for row, (name, rule) in enumerate(rules):
        y = 292 + row * 78
        d.parts.append(f'<path d="M24,{y:g}H880" stroke="{RULE}" stroke-width="1.5"/>')
        d.text(24, y + 24, name, size=15, bold=True)
        d.text(24, y + 43, rule, color=SOFT)
        for (left, wave_name, _), result in zip(columns, results):
            plays = result[row]
            wrong = plays and wave_name != "A hit"
            rect(d, left + 14, y + 18, 178, 42, FILLS["analog"] if plays else PANEL, KINDS["analog" if plays else "digital"][0], 7)
            label = "a drum, wrong" if wrong else "a drum" if plays else "silence"
            d.text(left + 103, y + 44, label, size=15, anchor="middle", bold=plays, color=INK)
    d.text(24, 544, "Example waves, not recordings. The decisions are calculated with the rules of my program. Rule 3 is in use.", color=SOFT)
    return d
