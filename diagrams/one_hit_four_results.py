"""How one hit on the pad sets four things in RudeBox, from its src/hit_detector.cpp, synth_voice.cpp and user_interface.cpp."""

from sketch import SOFT, Drawing


def draw():
    d = Drawing(
        920, 440,
        "One number carries the hit into the sound",
        "A block diagram of the RudeBox program. The wave from the pad goes to a block that finds how high it gets. The SENSITIVITY "
        "knob turns this height into one number, the strength, from 0 to 1. The strength goes to four places. "
        "The AMP VEL knob sets how much it changes the loudness. The PITCH DROP and PITCH VEL knobs set how much higher the pitch starts. "
        "The click at the beginning gets between 50 and 100 percent of the level set with the CLICK knob. "
        "The light on the panel gets brighter with a harder hit. The check that throws out false hits is left out.",
    )
    y = 235
    d.terminal(62, y, "pad", kind="analog")
    d.wire((67, y), (110, y), kind="analog", arrow=True)
    d.box(185, y, 150, 74, "Height", "how high does\nthe wave get?", kind="digital")
    d.wire((260, y), (300, y), kind="digital", arrow=True)
    d.box(375, y, 150, 74, "SENSITIVITY", "is that soft\nor hard?", kind="digital")
    d.wire((450, y), (490, y), kind="digital", arrow=True)
    d.box(555, y, 130, 74, "Strength", "one number,\n0 to 1", kind="analog")
    split = 655
    d.wire((620, y), (split, y), kind="digital")
    rows = (
        (100, "Loudness", "how much: AMP VEL"),
        (190, "Pitch at the start", "PITCH DROP, PITCH VEL"),
        (280, "Click", "50-100% of CLICK"),
        (370, "Light on the panel", "brighter = harder"),
    )
    d.wire((split, rows[0][0]), (split, rows[-1][0]), kind="digital")
    d.dot(split, y, kind="digital")
    for row, label, note in rows:
        d.wire((split, row), (695, row), kind="digital", arrow=True)
        d.box(795, row, 200, 62, label, note, kind="digital")
    d.text(24, 422, "Words in capitals are knobs on the panel. The check that throws out false hits is left out.", color=SOFT)
    return d
