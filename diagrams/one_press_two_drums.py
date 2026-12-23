"""One press of a test button, with and without the 60 ms lock. Calculated with an example wave.

The shape follows the description in the RudeBox README (Trigger polarity) and commit c9265a7: back through zero
after about 20 ms, then a weaker swing to the other side for more than 100 ms. The state machine is that of
src/hit_detector.cpp in that commit: blocks of 256 numbers, ready again only after a block that stays below 120.
The height of the wave is chosen for the example. Whether a second drum comes depends on where the blocks fall.
"""

import math

from how_loud_or_how_long import RATE, START, WINDOW, lasts, rect
from sketch import FILLS, INK, KINDS, PANEL, SILVER, SOFT, Drawing

BLOCK, QUIET, LOCK_MS = 256, 120, 60
LEAD = 200  # samples before the press


def press(count=12000):
    """What two capacitors in a row make of a steady voltage that is switched on."""
    fast, slow = 0.007, 0.12
    return [0] * LEAD + [
        int(4500 * (math.exp(-n / RATE / fast) / fast - math.exp(-n / RATE / slow) / slow) / (1 / fast - 1 / slow))
        for n in range(count)
    ]


def follow(wave, lock_ms):
    """Times in ms after the press: the drums, and the moments when the program is ready again."""
    state, window, locked, drums, ready = "ready", [], 0, [], []
    for begin in range(0, len(wave), BLOCK):
        block = [abs(v) for v in wave[begin:begin + BLOCK]]
        started_locked = state == "locked"
        for n, value in enumerate(block):
            if state == "locked":
                locked += 1
                continue
            if state == "ready" and value < START:
                continue
            window = [value] if state == "ready" else window + [value]
            state = "watching"
            if len(window) == WINDOW:
                state = "ready"
                if lasts(window):
                    state, locked = "locked", 0
                    drums.append((begin + n - LEAD) / RATE * 1000)
        if started_locked and locked >= int(RATE * lock_ms / 1000) and max(block) < QUIET:
            state = "ready"
            ready.append((begin + BLOCK - LEAD) / RATE * 1000)
    return drums, ready


def draw():
    wave = press()
    without, with_lock = follow(wave, 0), follow(wave, LOCK_MS)
    d = Drawing(
        900, 500,
        "One press of the button, two drums",
        "An example wave of a test button connected to the pad input, over 160 milliseconds. It jumps up far above the "
        "drawing, is back at zero after about 20 milliseconds and then swings weakly to the other side for more than 100 milliseconds. "
        f"Without the lock the program is ready again after about {without[1][0]:.0f} ms, in the quiet moment around zero, and in this example the weak swing plays a second drum "
        f"at about {without[0][1]:.0f} ms. With a lock of 60 ms it stays locked until the swing is quiet, at about {with_lock[1][0]:.0f} ms, "
        "and there is only one drum. A drum can start from 180, up or down, and quiet means a whole block below 120. Example wave drawn after a described measurement, not a recording. The times are calculated.",
    )
    c = d.chart(110, 78, 870, 262, (-6, 160), (-320, 420))
    rect(d, c.left, c.y(QUIET), c.right - c.left, c.y(-QUIET) - c.y(QUIET), SILVER)
    c.y_axis({START: "180", 0: "0", -START: "−180"}, "")
    points = [((n - LEAD) / RATE * 1000, v) for n, v in enumerate(wave) if n % 8 == 0 or n == LEAD]
    points = [(t, v) for t, v in points if -6 <= t <= 160]
    before = [p for p in points if p[0] < 0] + [(0, 0), (0, 420)]
    c.curve(before)
    c.curve([p for p in points if p[0] > 0 and p[1] <= 420])
    d.text(c.x(18), c.top + 12, "in between it goes far above this drawing", color=SOFT)
    d.text(c.right - 6, c.y(START) - 8, "a drum can start from 180, up or down", anchor="end", color=SOFT)
    d.text(c.right - 6, c.y(QUIET) + 20, "gray band: quiet, below 120", anchor="end", color=SOFT)
    d.text(c.x(62), c.y(-START) + 26, "the weak swing to the other side", color=SOFT)

    for top, name, (drums, ready) in ((292, "Without a lock", without), (376, "With a 60 ms lock", with_lock)):
        d.text(110, top, name, size=15, bold=True)
        rect(d, c.left, top + 12, c.right - c.left, 34, PANEL, KINDS["digital"][0])
        for drum in drums:
            end = next((t for t in ready if t > drum), 160)
            rect(d, c.x(drum), top + 12, c.x(end) - c.x(drum), 34, FILLS["digital"], KINDS["digital"][0])
            rect(d, c.x(drum) - 5, top + 7, 10, 44, KINDS["analog"][0])
        for number, drum in enumerate(drums):
            end = next((t for t in ready if t > drum), 160)
            label = "drum" if number == 0 else "second drum, wrong"
            if c.x(end) - c.x(drum) < 120 and number == 0:
                label = "drum, locked"
            else:
                label += ", locked"
            d.text(c.x(drum) + 12, top + 34, label, color=INK)
        if with_lock[0] == drums:
            d.text(c.x(ready[-1]) + 12, top + 34, "ready for the next hit")
        else:
            d.text(c.x(ready[0]) + 10, top + 34, "ready")
            d.text(c.x(ready[-1]) + 12, top + 34, "ready again")
    for value in (0, 20, 40, 60, 80, 100, 120, 140, 160):
        d.text(c.x(value), 444, f"{value} ms" if value == 160 else f"{value}", anchor="middle", color=SOFT)
    d.text(24, 468, "The 60 ms start at the drum. After them the program still waits until the signal is quiet.", color=SOFT)
    d.text(24, 488, "Example wave, drawn after a measurement and not a recording. The times are calculated for it.", color=SOFT)
    return d
