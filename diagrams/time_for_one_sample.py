"""Why one sound plays and several stutter, as an example with assumed times.

19 and 6 microseconds are the assumed times in test/test_i2s_transport of Samplotron. The 8 microseconds for
one sound are an example of this page. None of them was measured on the ESP32.
"""

from sketch import INK, ON_FILL, SOFT, Drawing, FILLS, KINDS

LIMIT = 1e6 / 44100
CALL = 6
BARS = (
    ("one sound,\na call for each sample", 8, CALL),
    ("several sounds,\na call for each sample", 19, CALL),
    ("several sounds,\na call for each block", 19, CALL / 128),
)


def draw():
    d = Drawing(
        900, 470,
        "Why it can stutter only when sounds overlap",
        "Three bars of the time that one sample takes, against a limit of 22.7 microseconds. One sound with a call for each "
        "sample: 8 for the sound and 6 for the call, 14 together. Several sounds with a call for each sample: 19 and 6, "
        "25 together, over the limit. Several sounds with a call for each block: 19 and 0.05, about 19, below the limit. "
        "The limit is calculated, the other times are only an example and were not measured on the ESP32.",
    )
    d.text(24, 58, "An example: only the limit is calculated, the times in the bars are assumed", color=SOFT)
    c = d.chart(80, 116, 720, 360, (0.4, 3.6), (0, 28))
    c.y_axis({0: "0", 10: "10", 20: "20"}, "microseconds for one sample")
    c.x_axis({})
    for n, (label, sound, call) in enumerate(BARS, 1):
        x, w = c.x(n), 104
        for low, high, kind, name in ((0, sound, "digital", "the sounds"), (sound, sound + call, "analog", "the call")):
            top, height = c.y(high), max(c.y(low) - c.y(high), 3)
            d.parts.append(
                f'<rect x="{x - w / 2:g}" y="{top:g}" width="{w}" height="{height:g}" fill="{FILLS[kind]}" '
                f'stroke="{KINDS[kind][0]}" stroke-width="1.5"/>'
            )
            if n == 2 and kind == "analog":
                d.text(x, top - 9, f"{name}: {CALL}", anchor="middle")  # clear of the line of the limit
            elif height > 20:
                d.text(x, top + height / 2 + 5, f"{name}: {high - low:g}", anchor="middle", color=ON_FILL[kind])
        if call < 1:
            d.text(x, c.y(20) - 5, "the call: 0.05", anchor="middle")
        d.text(x, c.bottom + 22, label, size=15, anchor="middle")
    y = c.y(LIMIT)
    d.parts.append(f'<path d="M{c.left},{y:g}H{c.right}" stroke="{INK}" stroke-width="2.5"/>')
    d.text(c.right + 10, y - 4, "the limit: 22.7", size=15, bold=True)
    d.text(c.right + 10, y + 15, "then the audio chip\nneeds the next one")
    d.text(24, 446, "Every sound adds work. In the last bar, 128 samples share one call.", size=15)
    return d
