"""What a core does when it has no work, without and with the idle callback of DubVoxBox (steady_load.cpp)."""

from sketch import SOFT, Drawing


def draw():
    d = Drawing(
        900, 330,
        "What a core does when it has no work",
        "Two flows. Without the fix: no work, the core sleeps, the current drops, until the next job. "
        "With the fix: no work, the callback counts to 1,000 and says call me again, and this repeats "
        "until the next job, so the core never sleeps.",
    )
    for y, title in ((105, "Without the fix"), (230, "With the fix")):
        d.text(24, y + 5, title, bold=True)
        d.box(215, y, 110, 50, "no work")
        d.wire((270, y), (330, y), arrow=True)
        d.box(810, y, 120, 50, "next job", kind="digital")
    d.box(420, 105, 180, 50, "the core sleeps", "the current drops", kind="power")
    d.wire((510, 105), (750, 105), arrow=True)
    d.box(420, 230, 180, 50, "count to 1,000", "in fast memory (IRAM)", kind="analog")
    d.wire((510, 230), (560, 230), arrow=True)
    d.box(635, 230, 150, 50, "\"call me again\"", kind="analog")
    d.wire((710, 230), (750, 230), arrow=True)
    d.wire((635, 255), (635, 290), (420, 290), (420, 255), kind="analog", arrow=True)
    d.text(527, 308, "again and again, so the core stays awake", size=14, anchor="middle", color=SOFT)
    return d
