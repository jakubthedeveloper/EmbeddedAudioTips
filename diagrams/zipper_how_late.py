"""How far behind the foot or the hand a glide is. Calculated, see zipper_stairs_or_slope.py."""

from sketch import INK, PAPER, SOFT, Drawing
from zipper_stairs_or_slope import FS, GLIDE_MS, READING_MS, every_sample, glide, knob_filter

LONG_MS, SLOW_MS = 500, 500


def draw():
    readings = LONG_MS // READING_MS
    jump = [1.0] * (readings * FS * READING_MS // 1000)
    # The filter's output starts from the heel, so its first value is already a quarter of the way.
    filtered = every_sample(knob_filter([0.0] + [1.0] * readings)[1:])
    curves = (
        (glide(filtered, SLOW_MS, 2), "digital", "the filter and a 500 ms glide"),
        (glide(jump, GLIDE_MS, 2), "power", "a 50 ms glide alone"),
        (glide(filtered, GLIDE_MS, 2), "analog", "my box, the filter and a 50 ms glide"),
    )
    half = [next(n for n, v in enumerate(values) if v >= 0.5) * 1000 / FS for values, _, _ in curves]
    d = Drawing(
        900, 450,
        "The toe goes down at once. When does the echo hear it?",
        "Three curves of how much of the voice goes into the echo after the pedal jumps from heel down to toe down. A glide of "
        f"50 ms alone is halfway at {half[1]:.0f} ms. My box, with the knob filter of 160 ms and then the glide of 50 ms, lets in a "
        f"quarter at 20 ms, is halfway at {half[2]:.0f} ms and almost there at 170 ms. The same filter with a glide of 500 ms lets in a quarter "
        f"only at 100 ms and is halfway at {half[0]:.0f} ms. A line marks a sixteenth note at 120 beats per minute, 125 ms. Calculated from "
        "the first reading that sees the toe down, which can come up to 10 ms after the foot.",
    )
    c = d.chart(80, 104, 860, 372, (0, LONG_MS), (0, 1.05))
    c.y_axis({0: "0", 0.25: "¼", 0.5: "½", 0.75: "¾", 1: "all"}, "how much of the voice goes into the echo")
    c.x_axis({0: "0", 100: "100", 200: "200", 300: "300", 400: "400", 500: "500 ms"})
    x = c.x(125)
    d.parts.append(f'<path d="M{x:g},{c.top}V{c.bottom}" stroke="{INK}" stroke-width="1.5" stroke-dasharray="6 4"/>')
    for values, kind, _ in curves:
        c.curve([(0, 0)] + [((n + 1) * 1000 / FS, v) for n, v in enumerate(values)][::40], kind=kind)
    d.text(x + 10, c.y(0.05), "a sixteenth note at 120 BPM, 125 ms")
    d.parts.append(f'<rect x="440" y="256" width="416" height="80" fill="{PAPER}"/>')
    for y, number in ((276, 1), (299, 2), (322, 0)):
        _, kind, label = curves[number]
        d.wire((448, y - 5), (482, y - 5), kind=kind)
        d.text(490, y, f"{label}: halfway at {half[number]:.0f} ms")
    d.text(24, 432, "Calculated, from the first reading that sees the toe down. That can be up to 10 ms after the foot.", color=SOFT)
    return d
