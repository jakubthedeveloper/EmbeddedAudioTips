"""One press of a key with a bouncing contact. The contact is an example, the notes follow the rule in Samplotron.

src/input.cpp: a scan every 5 ms, and a change counts when the readings have stayed the same for 35 ms.
The last row is another rule, which is not in Samplotron: play at once, and play again only after 35 ms of open.
"""

from sketch import FILLS, INK, KINDS, PANEL, PAPER, SILVER, SOFT, Drawing

SCAN, WAIT, END = 5, 35, 60
TOUCHES = ((3.0, 6.4), (7.2, 8.1), (8.9, 9.4), (11.2, END + 1))


def closed(t):
    return any(start <= t < end for start, end in TOUCHES)


def notes(wait):
    """Times of the notes, and the times when the wait started."""
    last = stable = False
    changed, played, starts = 0, [], []
    for t in range(0, END + 1, SCAN):
        down = closed(t)
        if down != last:
            last, changed = down, t
            starts.append(t)
        if down != stable and t - changed >= wait:
            stable = down
            if down:
                played.append(t)
    return played, starts


def notes_at_once(wait):
    """Times of the notes when the first touch plays and the key must then read open for the whole wait."""
    ready, open_since, played = True, 0, []
    for t in range(0, END + 1, SCAN):
        if closed(t):
            open_since = None
            if ready:
                played.append(t)
                ready = False
        else:
            open_since = t if open_since is None else open_since
            ready = ready or t - open_since >= wait
    return played


def rect(d, x, y, width, height, fill, stroke="none"):
    d.parts.append(
        f'<rect x="{x:g}" y="{y:g}" width="{width:g}" height="{height:g}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
    )


def draw():
    at_once, _ = notes(0)
    waited, starts = notes(WAIT)
    first = notes_at_once(WAIT)
    steady = TOUCHES[-1][0]
    d = Drawing(
        900, 556,
        "One press of a key, one note or two",
        f"An example of a bouncing contact over {END} milliseconds. It closes at {TOUCHES[0][0]:g} ms, opens and closes "
        f"three more times and is steady from {steady:g} ms. The program looks every 5 ms: at 5 ms the key is pressed, at "
        f"10 ms it is not, from 15 ms it is. If every change counted, there would be two notes, at {at_once[0]} and "
        f"{at_once[1]} ms. With the 35 ms wait, which starts again at each change, there is one note, at {waited[0]} ms. "
        f"With another rule, play first and wait later, there is one note at {first[0]} ms, and the key can play again only "
        "after it has read open for 35 ms. That rule is not in my box. "
        "The contact is an example, not a recording. The notes are calculated.",
    )
    c = d.chart(190, 80, 870, 470, (0, END), (0, 1))

    def x(t):
        return c.x(t)

    d.text(24, 100, "The contact", size=15, bold=True)
    points = [(0, 0)]
    for start, end in TOUCHES:
        points += [(start, 0), (start, 1), (min(end, END), 1)] + ([(end, 0)] if end <= END else [])
    d.wire(*[(x(t), 120 - 36 * level) for t, level in points], kind="analog")
    d.text(x(0), 139, "open", color=SOFT)
    d.text(x(30), 106, "closed and steady", anchor="middle", color=SOFT)

    d.text(24, 173, "The program looks", size=15, bold=True)
    for t in range(0, END + 1, SCAN):
        down = closed(t)
        d.parts.append(
            f'<circle cx="{x(t):g}" cy="168" r="8" fill="{KINDS["analog"][0] if down else PAPER}" '
            f'stroke="{KINDS["analog"][0]}" stroke-width="2"/>'
        )
    d.text(x(0) - 8, 202, "every 5 ms: full circle = key pressed, empty = not pressed", color=SOFT)

    for top, name, note, played in (
        (232, "Every change", "counts", at_once), (310, "A 35 ms wait,", "as in my box", waited),
        (388, "Play first, wait", "later, not in my box", first),
    ):
        d.text(24, top + 18, name, size=15, bold=True)
        d.text(24, top + 37, note, size=15, bold=True)
        rect(d, x(0), top, x(END) - x(0), 44, PANEL, KINDS["digital"][0])
        if played == waited:
            for number, start in enumerate(starts):
                end = starts[number + 1] if number + 1 < len(starts) else played[0]
                rect(d, x(start), top, x(end) - x(start), 44, FILLS["digital"] if number == len(starts) - 1 else SILVER,
                     KINDS["digital"][0])
            d.text((x(starts[-1]) + x(played[0])) / 2, top + 28, "nothing changes for 35 ms", anchor="middle")
        if played == first:
            rect(d, x(first[0]), top, x(END) - x(first[0]), 44, FILLS["digital"], KINDS["digital"][0])
            d.text(x(18), top + 28, "can play again only after it has read open for 35 ms")
        for number, t in enumerate(played):
            rect(d, x(t) - 5, top - 5, 10, 54, KINDS["analog"][0])
            d.text(x(t) + 12, top + 28, "note" if number == 0 else "second note, wrong", color=INK)
    for t in range(0, END + 1, 10):
        d.text(x(t), 462, f"{t} ms" if t == END else f"{t}", anchor="middle", color=SOFT)
    d.text(24, 504, "In my box the wait starts again at every change that the program sees.", size=15)
    d.text(24, 530, "The contact is an example, not a recording. The notes in all three rows are calculated.", color=SOFT)
    return d
