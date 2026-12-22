"""Three ways to send a voice and its echo to one output, compared.

Based on section 4 of DubVoxBox SPEC.md. 7.74 ms: docs/device/stage-2.md, Latency.
"""

from sketch import SOFT, Drawing

THROUGH = "digital"  # in, processor and out share one look: here only the route matters

ROWS = (
    # title, voice goes round, voice goes through the processor, what the processor sends, results
    ("My box: voice analog, echo digital", True, "echo", ("on time", "none", "plays on")),
    ("Voice on both paths", True, "voice + echo", ("on time, and again\n7.74 ms later", "yes", "plays on")),
    ("Everything digital", False, "voice + echo", ("7.74 ms late", "none", "stops too")),
)
COLUMNS = (("The voice comes out", 490), ("Comb", 672), ("Program stops:\nthe voice", 766))


def draw():
    d = Drawing(
        900, 560,
        "How many ways out does the voice have?",
        "Three ways to build an echo box. Voice analog and echo digital: the voice comes out on "
        "time, there is no comb, and the voice plays on when the program stops. Voice on both "
        "paths: it comes out on time and again 7.74 ms later, which makes a comb. Everything "
        "digital: no comb, but the voice is 7.74 ms late and stops when the program stops.",
    )
    for label, x in COLUMNS:
        d.text(x, 74, label, size=14, color=SOFT)
    for number, (title, around, sends, results) in enumerate(ROWS):
        top = 112 + number * 142
        d.wire((24, top), (876, top))
        d.text(24, top + 26, title, size=15, bold=True)
        direct, low = top + 54, top + 100
        d.text(24, direct + 5, "mic", size=14)
        if around:
            d.wire((56, direct), (398, direct), kind="analog", arrow=True)
            d.text(230, direct - 8, "voice", size=14, anchor="middle")
        start = [(100, direct)] if around else [(56, direct), (100, direct)]
        d.wire(*start, (100, low), (128, low), kind=THROUGH, arrow=True)
        if around:
            d.dot(100, direct, kind="analog")
        d.box(172, low, 88, 38, "ESP32", kind=THROUGH)
        end = [(375, low), (375, direct + 3)] if around else [(375, low), (375, direct), (398, direct)]
        d.wire((216, low), *end, kind=THROUGH, arrow=True)
        d.text(226, low - 9, sends, size=14)
        d.text(404, direct + 5, "out", size=14)
        for (_, x), result in zip(COLUMNS, results):
            d.text(x, direct + 5, result, size=15, bold=True)
    d.wire((24, 540), (58, 540), kind="analog")
    d.text(66, 545, "straight through, analog", size=14, color=SOFT)
    d.wire((270, 540), (304, 540), kind=THROUGH)
    d.text(312, 545, "through the codec and the processor", size=14, color=SOFT)
    return d
