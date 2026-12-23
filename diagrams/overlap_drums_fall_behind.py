"""How far the drum loop fell behind while sounds overlapped. Measured on a recording of Samplotron.

From docs/measurements/sample-test-2026-09-09.md: recording time minus the place in the source file.
The first place is 0.9 s into the loop and is the zero here. Drum patterns repeat, so the values are rounded.
"""

from sketch import GLOW, INK, SOFT, Drawing

POINTS = ((22.0, 21.099841), (23.0, 21.099728), (25.5, 21.168707), (26.0, 21.199887))


def draw():
    first = POINTS[0][1]
    lags = [(t - POINTS[0][0], (shift - first) * 1000) for t, shift in POINTS]
    d = Drawing(
        900, 430,
        "While other sounds played, the drums fell behind",
        "How far the drum loop in the recording is behind its file, at four places. At the first measured place, "
        "0.9 s into the loop, counted as 0. After 1 second 0. After 3.5 seconds about 70 milliseconds. After 4 seconds about 100 milliseconds. A sixteenth note at 120 beats a minute "
        "is 125 milliseconds. Measured on a recording of the sampler, before the fix.",
    )
    d.text(24, 58, "Measured on a recording of the sampler with several sounds at once, before the fix", color=SOFT)
    c = d.chart(80, 116, 700, 346, (-0.2, 4.4), (0, 140))
    c.y_axis({0: "0", 50: "50", 100: "100"}, "milliseconds behind, compared with the first place")
    c.x_axis({n: str(n) for n in range(5)}, "seconds after the first measured place")
    y = c.y(125)
    d.parts.append(f'<path d="M{c.left},{y:g}H{c.right}" stroke="{INK}" stroke-width="2"/>')
    d.text(c.right + 10, y - 2, "for comparison,\n125 ms: a sixteenth\nnote at 120 beats\na minute")
    c.curve(lags, kind="digital")
    for t, lag in lags:
        d.parts.append(f'<circle cx="{c.x(t):g}" cy="{c.y(lag):g}" r="7" fill="{GLOW}"/>')
        d.dot(c.x(t), c.y(lag), kind="analog")
        d.text(c.x(t) - 12, c.y(lag) - 12, "0 ms" if lag < 1 else f"about {round(lag, -1):.0f} ms", size=16, bold=True, anchor="end" if lag > 1 else "start")
    d.text(24, 412, "Measured at four places. The first one counts as 0. The dashed line only joins them.", color=SOFT)
    return d
