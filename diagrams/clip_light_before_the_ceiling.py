"""Three example hits against the ceiling of the codec and the -3 dBFS line. Calculated.

The threshold is CLIP_THRESHOLD_DBFS of DubVoxBox (lib/fx_core/src/fx_config.h).
"""

import math

from sketch import INK, LIT, PAPER, SOFT, Drawing

THRESHOLD = 10 ** (-3 / 20)
END_MS = 20
HITS = (
    # title, peak in dBFS that the hit would need, lit, note
    ("Fits", -9, False, "the light is dark"),
    ("Close to the ceiling", -1.5, True, "the light is on,\nthe wave is still whole"),
    ("Too loud", 5, True, "the light is on,\nthe tops are cut off"),
)


def hit(ms, peak):
    """A 250 Hz tone that dies away, scaled so that its first top reaches the peak."""
    wave = lambda t: math.sin(2 * math.pi * 250 * t / 1000) * math.exp(-t / 9)
    top = max(wave(n / 100) for n in range(200))
    return 10 ** (peak / 20) * wave(ms) / top


def draw():
    d = Drawing(
        900, 420,
        "The light comes on a little before the codec's ceiling",
        "Three example hits, calculated for the codec alone; a stage before it can clip earlier. The first peaks at -9 dBFS and the light is dark. The "
        "second peaks at -1.5 dBFS, above the line at -3 dBFS, so the light is on and the wave is "
        "still whole. The third would need 5 dB more than the codec can hold, so its tops are cut "
        "off flat at 0 dBFS, and the light is on.",
    )
    for number, (title, peak, lit, note) in enumerate(HITS):
        left = 130 + number * 258
        c = d.chart(left, 122, left + 230, 322, (0, END_MS), (-1.12, 1.12))
        d.parts.append(
            f'<circle cx="{left + 11}" cy="77" r="10" fill="{LIT if lit else PAPER}" stroke="{INK}" stroke-width="2"/>'
        )
        d.text(left + 30, 82, title, size=15, bold=True)
        for level, kind in ((1, "power"), (THRESHOLD, "digital")):
            for sign in (1, -1):
                d.wire((left, c.y(sign * level)), (left + 230, c.y(sign * level)), kind=kind)
        points = [(n / 20, max(-1, min(1, hit(n / 20, peak)))) for n in range(END_MS * 20 + 1)]
        c.curve(points)
        d.text(left, 352, note, size=14)
        if number == 0:
            d.text(120, c.y(1) - 13, "codec's ceiling,\n0 dBFS", size=14, anchor="end", color=SOFT)
            d.text(120, c.y(THRESHOLD) + 9, "light, -3 dBFS", size=14, anchor="end", color=SOFT)
    d.text(24, 402, "Calculated example hits, 20 ms each. The codec alone: a stage before it can clip earlier.",
           size=14, color=SOFT)
    return d
