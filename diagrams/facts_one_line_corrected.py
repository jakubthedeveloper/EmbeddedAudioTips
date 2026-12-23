"""How one wrong line in the file of facts was corrected. DubVoxBox docs/platform/FACTS.md, commits 0287a79 and 55aaffa.

The lines are in simpler words. The originals speak of std::atomic<uint32_t>, exchange and -mdisable-hardware-atomics.
"""

from sketch import SOFT, Drawing


def draw():
    d = Drawing(
        900, 520,
        "One wrong line, and what became of it",
        "Before: one line in the file. Fact: the swap never needs a lock. Source: output of the compiler. What the line didn't "
        "say: the compiler was asked on its own, without the settings of my program. Then the real program gave a different answer. "
        "After: the old line, kept with its condition, and two new ones, put together here. The old line: with the compiler alone, without my program's settings, the swap "
        "never needs a lock, for the real program see the next line. The new lines: in my program the swap needs no lock in the "
        "memory inside the ESP32, but in the memory outside it takes one. Source: the real program and the library it uses. "
        "The swap is how one core hands the knob positions to the other. The lines are in simpler words than in the file.",
    )

    def card(x, y, width, height, head, lines, source, kind):
        d.box(x + width / 2, y + height / 2, width, height, "", kind=kind)
        d.text(x + 18, y + 28, head, size=14, color=SOFT)
        d.text(x + 18, y + 56, lines, size=16, bold=True)
        d.text(x + 18, y + height - 16 - 18 * source.count("\n"), source, size=14)

    card(24, 56, 410, 122, "The old line", "The swap never needs a lock.", "Source: output of the compiler", "digital")
    d.text(462, 92, "What it didn't say:", size=15, bold=True)
    d.text(462, 114, "the compiler was asked on its own,\nwithout the settings of my program.", size=15)
    d.wire((229, 180), (229, 268), arrow=True)
    d.text(250, 230, "The real program gave a different answer.", size=15, bold=True)
    card(24, 272, 410, 190, "The old line, now with its condition",
         "With the compiler alone, without\nmy program's settings, the swap\nnever needs a lock.",
         "For the real program see the next line.\nSource: output of the compiler", "digital")
    card(466, 272, 410, 190, "Two new lines, put together",
         "In my program it needs no lock in\nthe memory inside the ESP32.\nIn the memory outside it takes one.",
         "Source: the real program\nand the library it uses", "analog")
    d.text(24, 498, "The swap is how one core hands the knob positions to the other. In simpler words than in the file.", color=SOFT)
    return d
