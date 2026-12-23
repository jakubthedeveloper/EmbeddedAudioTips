"""Hum lines of the DubVoxBox in two recordings, from docs/analog/README.md, Hum (2026-12-20)."""

from sketch import FILLS, KINDS, SOFT, Drawing

FLOOR = -100
# Line and suspect, level with the knob-reading chip powered (noise-lr.wav), and unpowered (noise-no-ads.wav), dBFS.
LINES = [
    ("100 Hz\nknob reading,\nmost likely", -44.1, -71.3),
    ("689 Hz\naudio block", -40.0, -44.7),
    ("1378 Hz\naudio block,\n2nd harmonic", -48.8, -51.2),
]


def draw():
    d = Drawing(
        860, 470,
        "Three tones in the hum, and their suspects",
        "Measured levels of three hum tones in two recordings. With the knob-reading chip powered: "
        "100 Hz at -44.1, 689 Hz at -40.0 and 1378 Hz at -48.8 dBFS. With it "
        "unpowered: -71.3, -44.7 and -51.2 dBFS.",
    )
    for x, kind, label in ((24, "analog", "knob-reading chip powered"), (300, "plain", "knob-reading chip unpowered")):
        d.parts.append(f'<rect x="{x}" y="55" width="16" height="16" rx="3" fill="{FILLS[kind]}" stroke="{KINDS[kind][0]}" stroke-width="1.5"/>')
        d.text(x + 24, 68, label, size=14)

    c = d.chart(80, 130, 830, 360, (0.5, 3.5), (FLOOR, -30))
    c.y_axis({v: f"{v}".replace("-", "−") for v in range(-90, -29, 20)}, "Level in dBFS, measured. Higher is louder.")
    c.x_axis({})
    for number, (name, powered, unpowered) in enumerate(LINES, start=1):
        c.bar(number, powered, f"{powered:.1f}".replace("-", "−"), kind="analog", width=46, shift=-29)
        c.bar(number, unpowered, f"{unpowered:.1f}".replace("-", "−"), kind="plain", width=46, shift=29)
        frequency, suspect = name.split("\n", 1)
        d.text(c.x(number), 384, frequency, size=15, anchor="middle", bold=True)
        d.text(c.x(number), 404, suspect, size=14, anchor="middle", color=SOFT)
    d.text(24, 452, "VOLUME at maximum in both. The firmware was not the same.", size=14, color=SOFT)
    return d
