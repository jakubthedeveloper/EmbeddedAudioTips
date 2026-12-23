"""Where the pedal's travel lands on the converter's scale with other pull-up resistors.

The 3.9 kohm row is measured (DubVoxBox docs/analog/README.md, Pedal input). The others are calculated from the pedal's
resistance that gives those two readings.
"""

from sketch import FILLS, INK, KINDS, PAPER, RULE, SOFT, Drawing

FULL, PULL_UP, HEEL, TOE = 255, 3.9, 75, 196


def pedal_kilohms(reading):
    return PULL_UP * reading / (FULL - reading)


def reading(pedal, pull_up):
    return round(FULL * pedal / (pedal + pull_up))


def draw():
    values = (0.39, 3.9, 10, 39)
    ends = [(reading(pedal_kilohms(HEEL), v), reading(pedal_kilohms(TOE), v)) for v in values]
    names = ("390 Ω", "3.9 kΩ, mine", "10 kΩ", "39 kΩ")
    d = Drawing(
        900, 440,
        "The pull-up decides how much of the scale the pedal uses",
        "Four bars on the converter's scale from 0 to 255 show the readings from heel to toe with different pull-up "
        "resistors. " + " ".join(f"{n}: {a} to {b}, {b - a} steps." for n, (a, b) in zip(names, ends))
        + " An empty jack reads 255 with every one of them. Without a pull-up the pedal reads about 0 all the way and "
        "an empty jack wanders. The 3.9 kilohm bar is measured with an M-Audio EX-P, sensitivity knob at minimum, and "
        "the rest is calculated from it.",
    )
    c = d.chart(180, 90, 790, 330, (0, FULL), (0, 1))
    for tick in (0, 64, 128, 192, 255):
        c._line(c.x(tick), c.top, c.x(tick), 280, RULE, 1)
        d.text(c.x(tick), c.bottom + 20, str(tick), anchor="middle", color=SOFT)
    for row, (name, (low, high)) in enumerate(zip(names, ends)):
        y = 112 + row * 48
        kind = "analog" if name.endswith("mine") else "digital"
        d.text(24, y + 5, name, size=16, bold=kind == "analog")
        x, width = c.x(low), c.x(high) - c.x(low)
        d.parts.append(f'<rect x="{x:g}" y="{y - 14}" width="{width:g}" height="28" rx="4" '
                       f'fill="{FILLS[kind]}" stroke="{KINDS[kind][0]}" stroke-width="1.5"/>')
        d.text(x + width / 2, y + 5, f"{high - low} steps", anchor="middle", bold=True)
        d.parts.append(f'<rect x="{x - 82:g}" y="{y - 12}" width="78" height="24" fill="{PAPER}"/>')
        d.text(x - 10, y + 5, f"{low} to {high}", anchor="end")
        d.parts.append(f'<circle cx="{c.x(FULL):g}" cy="{y}" r="6" fill="{INK}"/>')
    d.text(24, 309, "none", size=16)
    d.text(c.x(0) + 8, 309, "the pedal reads about 0 all the way, an empty jack wanders")
    d.text(c.x(FULL), 76, "empty jack", anchor="middle", bold=True)
    d.text(24, 392, "Bars: from heel down to toe down. 3.9 kΩ: measured with an M-Audio EX-P, sensitivity knob at\n"
           "minimum. The rest: calculated from it.", color=SOFT)
    return d
