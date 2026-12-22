"""How Samplotron handled a sound, before and now, when it was played again before it ended.

From commits cff8162 and 9abbebd. An illustration, not to scale.
"""

from sketch import SOFT, Drawing

LEFT, HIT, RIGHT = 330, 510, 850
MS = 12  # pixels in one millisecond


def lane(d, y, name, *outline):
    d.text(LEFT - 12, y - 6, name, size=14, anchor="end", color=SOFT)
    d.wire(*[(x, y - height) for x, height in outline])


def row(d, y, title, note, old, new):
    d.text(24, y + 4, title, size=15, bold=True)
    d.text(24, y + 24, note, size=14, color=SOFT)
    lane(d, y + 12, "old", *old)
    lane(d, y + 50, "new", *new)


def draw():
    d = Drawing(
        900, 300,
        "The same pad, hit again before the sound has ended",
        "Two timelines. Before, a cut: the old sound stops dead at the second hit and the new one "
        "begins. Today, the old sound "
        "fades out in 6 milliseconds while the new one plays.",
    )
    top = 22
    new = [(HIT, 0), (HIT, top), (RIGHT, top), (RIGHT, 0), (HIT, 0)]

    # Today every sound also starts with a ramp of about 0.8 ms.
    ramped = [(HIT, 0), (HIT + 0.8 * MS, top), *new[2:]]

    def old(*tail):
        return [(LEFT, 0), (LEFT, top), *tail, (LEFT, 0)]

    d.text(HIT, 68, "second hit", size=14, anchor="middle")
    d.wire((HIT, 76), (HIT, 262), kind="power")
    row(d, 110, "Before", "one voice, so the\nold sound is cut", old((HIT, top), (HIT, 0)), new)
    row(d, 210, "Today", "the old sound fades\nin 6 ms", old((HIT, top), (HIT + 6 * MS, 0)), ramped)
    d.text(HIT + 90, 256, "starts with a 0.8 ms ramp", size=14)
    d.text(24, 286, "Illustration, not to scale. Height is loudness, time runs to the right.", size=14, color=SOFT)
    return d
