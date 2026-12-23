"""Where the rounding sits: just before a number is stored that will be used again.

DubVoxBox lib/fx_core/src/effects/tape_delay.cpp (TapeDelay::loopInput) for the echo, and
effects/plate_reverb.cpp (damped_ and bandLimited_) for the filter, simplified.
"""

from sketch import SOFT, Drawing


def draw():
    d = Drawing(
        900, 420,
        "Round the number just before it is stored",
        "An echo and a filter with one stored number, simplified. In the echo, the new sound and 0.7 of the old repeat "
        "are added. A result below 1e-15 is stored as 0, any other is stored as it is. The echo memory gives the "
        "output and also the repeat that goes back to the start. In the filter, the new result is checked in the "
        "same way before it is stored and used in the next mix. The output needs no rounding of its own: when "
        "the memory holds zeros, zeros come out.",
    )
    d.text(24, 60, "Simplified. The same step in an echo and in a filter.", color=SOFT)
    for y, name, add, store, back in (
        (130, "Echo", "add", "echo memory", "× 0.7, the feedback"),
        (300, "Filter with one stored number", "mix", "last result", "goes into the next mix"),
    ):
        d.text(24, y - 34, name, size=16, bold=True)
        d.text(24, y + 5, "sound in")
        d.wire((92, y), (150, y), kind="digital", arrow=True)
        d.box(196, y, 92, 50, add, kind="digital")
        d.wire((242, y), (300, y), kind="digital", arrow=True)
        d.box(402, y, 204, 56, "below 1e-15? store 0", "if not, store it as it is", kind="analog")
        d.wire((504, y), (562, y), kind="digital", arrow=True)
        d.box(640, y, 156, 50, store, kind="digital")
        d.wire((718, y), (800, y), kind="digital", arrow=True)
        d.text(810, y + 5, "sound out")
        d.dot(750, y, kind="digital")
        d.wire((750, y), (750, y + 66), (196, y + 66), (196, y + 25), kind="digital", arrow=True)
        d.text(470, y + 88, back, anchor="middle", color=SOFT)
    return d
