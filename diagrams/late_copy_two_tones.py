"""A tone and its copy, 7.74 ms late, for two tones. Calculated.

The delay is the measured way through the ESP32 and the codec of DubVoxBox
(docs/device/stage-2.md, Latency). The copy is drawn as loud as the voice.
"""

import math

from sketch import SOFT, Drawing

DELAY_MS = 7.74
END_MS = 30
UNIT = 26  # pixels for the height of one tone
ROWS = (("the voice", "analog", 122, 1), ("the copy", "digital", 208, 1), ("both together", "plain", 322, 2))


def voice(ms, hz):
    return math.sin(2 * math.pi * hz * ms / 1000) if ms >= 0 else 0.0


def column(d, left, hz, title):
    d.text(left, 74, title, size=15, bold=True)
    curves = {
        "the voice": lambda ms: voice(ms, hz),
        "the copy": lambda ms: voice(ms - DELAY_MS, hz),
        "both together": lambda ms: voice(ms, hz) + voice(ms - DELAY_MS, hz),
    }
    for name, kind, middle, height in ROWS:
        c = d.chart(left, middle - UNIT * height, left + 340, middle + UNIT * height, (0, END_MS), (-height, height))
        c.y_axis({0: ""}, "")
        c.curve([(n / 10, curves[name](n / 10)) for n in range(END_MS * 10 + 1)], kind=kind)
    late = c.x(DELAY_MS)
    d.wire((late, 96), (late, 374), kind="power")
    c.x_axis({0: "0", DELAY_MS: "7.74", 20: "20", END_MS: "30 ms"})
    d.text(left, 420, "the dotted line: the copy arrives", size=14, color=SOFT)


def draw():
    d = Drawing(
        900, 476,
        "The same 7.74 ms, two different tones",
        "Two columns, each with a tone of the voice, its copy 7.74 milliseconds later and the two "
        "added together, for a copy that is not inverted. At 196 Hz, the note G3, the copy goes down when the voice goes up, and "
        "almost nothing is left. At 262 Hz, middle C, they move together and the sum is twice "
        "as high.",
    )
    for name, _, middle, _ in ROWS:
        d.text(122, middle + 5, name, size=14, anchor="end")
    column(d, 138, 196.00, "G3, 196 Hz: the copy cancels it")
    column(d, 526, 261.63, "Middle C, 262 Hz: the copy doubles it")
    d.text(24, 456, "Calculated for two pure tones and a copy as loud as the voice, not inverted.", size=14, color=SOFT)
    return d
