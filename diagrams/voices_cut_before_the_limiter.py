"""The order of the steps in Samplotron's mixer before and after commit 0ee2330. Small waves are an illustration."""

import math

from sketch import SOFT, Drawing

LOUD = 1.7


def tall(x):
    return LOUD * math.sin(x)


def flat(x):
    return max(-1, min(1, tall(x)))


def fits(x):
    return math.sin(x)


def small_wave(d, x, y, function, kind):
    """Three waves between two ceilings, 78 wide."""
    c = d.chart(x - 39, y - 34, x + 39, y + 34, (0, 1), (-1.8, 1.8))
    for sign in (1, -1):
        d.wire((c.left, c.y(sign)), (c.right, c.y(sign)), kind="power")
    c.curve([(n / 120, function(n / 120 * 4 * math.pi)) for n in range(121)], kind=kind)


def draw():
    d = Drawing(
        950, 520,
        "The limiter has to come before the cut",
        "Two orders of the same steps. Before: each sound is turned down to 22% or less, the sounds are added with room above the ceiling, the sum is cut to fit the 16-bit output, "
        "then comes the limiter, which gets tops that are already flat, then the codec. Now: each sound keeps its own volume, the sounds are "
        "added with room above the ceiling, the limiter gets the whole wave and turns it down, then it has to fit the output with nothing left to cut, then the codec. "
        "The small waves show a sum that is too loud, an illustration.",
    )
    d.text(24, 58, "The small waves show a sum that is too loud. An illustration, the dotted lines are the ceiling.", color=SOFT)
    centers = (104, 332, 560, 788)
    rows = (
        (202, "Before", (("Sounds", "each turned down\nto 22% or less"), ("Add", "with room above\nthe ceiling"), ("Cut to fit", "what is over the\nceiling is lost"), ("Limiter", "gets flat tops")), (None, tall, flat, flat), 3),
        (410, "Now", (("Sounds", "each at its\nown volume"), ("Add", "with room above\nthe ceiling"), ("Limiter", "gets the\nwhole wave"), ("Fit the output", "nothing left\nto cut")), (None, tall, fits, fits), 2),
    )
    for y, name, blocks, waves, marked in rows:
        d.text(24, y - 88, name, size=17, bold=True)
        for n, (x, (label, note)) in enumerate(zip(centers, blocks)):
            d.box(x, y, 150, 84, label, note, kind="analog" if n == marked else "plain")
            end = centers[n + 1] - 75 if n < 3 else 930
            d.wire((x + 75, y), (end, y), arrow=True)
        for n, function in enumerate(waves):
            if function:
                x = centers[n] + 114 if n < 3 else 893
                small_wave(d, x, y - 86, function, "analog" if function is fits else "plain")
        d.text(926, y + 28, "codec", size=15, anchor="end")
    d.text(24, 494, "The old limiter got tops that were already flat, and it can't make them round again.", size=15)
    return d
