"""Load of the same effect built in four ways, measured on the ESP32 of DubVoxBox.

docs/device/stage-2.md and tasks/D03a-fast-build-and-hot-code-in-iram.md: average and slowest block with silence
at the input (case "silent"), slowest block of the case "glide". The deadline is 348,299 cycles.
"""

from sketch import INK, KINDS, FILLS, ON_FILL, SOFT, Drawing

DEADLINE = 348299
BUILDS = (
    ("1. as it comes\n-Os", 457057 / DEADLINE * 100, 133.4, 174.0),
    ("2. for speed\n-O2", 311070 / DEADLINE * 100, 91.1, 120.2),
    ("3. files joined, a trial\n-O2 and LTO", 235841 / DEADLINE * 100, 121.0, 149.0),
    ("4. and in fast memory\n-O2, LTO, IRAM", 214567 / DEADLINE * 100, 63.2, 93.4),
)
KEYS = (
    ("digital", "average block, silence going in"),
    ("power", "slowest block, silence going in"),
    ("analog", "slowest block with a steady tone going in, while TIME jumps from end to end"),
)


def draw():
    d = Drawing(
        900, 590,
        "The same effect, built in four ways",
        "Bars of the time a block takes, as a percentage of the 1.45 milliseconds it has. In each group: the "
        "average block and the slowest block with silence going in, and the slowest block with a steady "
        "tone going in, while TIME jumps from end to end. As it comes, -Os: 131, 133, 174. For speed, -O2: 89, 91, 120. With the files "
        "joined, -O2 and LTO: 68, 121, 149. With the busy code in fast memory too, -O2, LTO and IRAM: 62, 63, "
        "93. The limit is 100. Measured on the ESP32 with nothing else running.",
    )
    d.text(24, 58, "Measured on the ESP32 of my echo box, with nothing else running", color=SOFT)
    for row, (kind, label) in enumerate(KEYS):
        y = 84 + row * 23
        d.parts.append(
            f'<rect x="24" y="{y - 12}" width="22" height="15" rx="3" fill="{FILLS[kind]}" '
            f'stroke="{KINDS[kind][0]}" stroke-width="1.5"/>'
        )
        d.text(56, y, label)
    chart = d.chart(76, 192, 876, 490, (0.5, 4.5), (0, 180))
    chart.y_axis({v: f"{v} %" for v in (0, 50, 100, 150)}, "Part of the 1.45 ms that a block has")
    for number, (_, average, slowest, jump) in enumerate(BUILDS, 1):
        for shift, value, kind in ((-54, average, "digital"), (0, slowest, "power"), (54, jump, "analog")):
            chart.bar(number, value, kind=kind, width=48, shift=shift)
            d.text(chart.x(number) + shift, chart.bottom - 12, f"{value:.0f}", size=15, anchor="middle", bold=True,
                   color=ON_FILL[kind])
    d.wire((chart.left, chart.y(100)), (chart.right, chart.y(100)), kind="plain")
    d.text(chart.right, chart.y(100) - 10, "above 100 % the block is late", anchor="end", color=INK)
    chart.x_axis({n: label for n, (label, *_) in enumerate(BUILDS, 1)})
    d.text(24, 566, "Builds 2 and 3 use the new settings for the whole program, build 4 only for the sound code.",
           color=SOFT)
    return d
