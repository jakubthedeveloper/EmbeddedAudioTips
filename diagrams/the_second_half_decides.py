"""The jump and the hit seen by the rule in use. Calculated with the example waves from how_loud_or_how_long.py."""

from how_loud_or_how_long import FOLLOW, HALF, RATE, TAIL_RATIO, first_window, hit, jump, lasts, measure, rect
from sketch import FILLS, GLOW, INK, KINDS, PANEL, SOFT, Drawing


def draw():
    d = Drawing(
        900, 540,
        "The second half decides",
        "The jump and the hit from the same height, 1000, over the 2.9 milliseconds that the program watches. Only the size of "
        "each number is drawn, without its sign. The second half is marked in light blue. Three checks. At least 48 of the 128 numbers reach "
        "100: the jump has 128, the hit 122, both pass. At least 16 numbers of the second half reach 100: the jump has 64, "
        "the hit 61, both pass. The highest number of the second half is at least 20 percent of the highest of all: the "
        "jump has 15 percent and fails, the hit has 92 percent and passes. So the jump is silent and the hit plays a drum. "
        "Example waves, not recordings. The counts are calculated.",
    )
    ms = 1000 / RATE
    for left, name, wave in ((80, "The jump", jump()), (500, "The hit", hit())):
        window = first_window(wave)[1]
        m = measure(window)
        c = d.chart(left, 92, left + 370, 292, (0, len(window) * ms), (0, 1050))
        d.text(left, 74, name, size=16, bold=True)
        rect(d, c.x(HALF * ms), c.top, c.right - c.x(HALF * ms), c.bottom - c.top, GLOW)
        c.y_axis({0: "0", FOLLOW: "100", 1000: "1000"}, "")
        c.x_axis({0: "0", HALF * ms: "1.45", len(window) * ms: "2.9 ms"})
        c.curve([(n * ms, value) for n, value in enumerate(window)])
        limit = m["highest"] * TAIL_RATIO
        d.wire((c.x(HALF * ms), c.y(limit)), (c.right, c.y(limit)), kind="power")
        if name == "The jump":
            d.text(c.right - 6, c.y(limit) - 9, "20% of the highest number", anchor="end")
        share = m["tail highest"] / m["highest"]
        checks = (
            (f"{m['active']} of 128 numbers reach 100", "at least 48", m["active"] >= 48),
            (f"{m['tail active']} of them in the second half", "at least 16", m["tail active"] >= 16),
            (f"the second half keeps {share:.0%}", "at least 20%", share >= TAIL_RATIO),
        )
        for row, (found, needed, passed) in enumerate(checks):
            y = 346 + row * 30
            d.text(left, y, found, size=15, bold=not passed)
            d.text(left + 235, y, needed, color=SOFT)
            d.text(left + 370, y, "yes" if passed else "no", size=15, anchor="end", bold=True)
        plays = lasts(window)
        rect(d, left, 428, 370, 44, FILLS["analog"] if plays else PANEL, KINDS["analog" if plays else "digital"][0], 7)
        d.text(left + 185, 455, "a drum" if plays else "silence", size=16, anchor="middle", bold=True, color=INK)
    d.text(24, 502, "Only the size of each number is drawn, without its sign. Light blue: the second half.", color=SOFT)
    d.text(24, 522, "Example waves, not recordings. The counts are calculated with the rule that my program uses.", color=SOFT)
    return d
