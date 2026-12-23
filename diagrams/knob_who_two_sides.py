"""Which jobs AI did and which ones needed a person, in the tests of DubVoxBox.

From docs/device/stage-2.md, docs/hardware-testing.md and DEVICE_PLAN.md section 6 in DubVoxBox.
"""

from sketch import PANEL, SOFT, Drawing

AI = ("write the program", "load it into the box", "play a test tone and record", "read levels, times and errors", "keep the notes")
ME = ("solder and move wires", "turn knobs, press the pedal", "listen and play music", "say what I did and heard", "decide how it should sound")


def draw():
    d = Drawing(
        900, 420,
        "Who does what",
        "Two lists with the box between them. AI, at the computer: write the program, load it into the box, play a test tone and "
        "record, read levels, times and errors, keep the notes. Me, at the bench: solder and move wires, turn knobs and press the "
        "pedal, listen and play music, say what I did and heard, decide how it should sound. AI sends to the box and reads from it "
        "over USB, directly and through a mixer. I work on the box with my hands and hear it with my ears. "
        "From AI to me goes one request, and from me to AI goes what I did and what I heard.",
    )
    for x, name, place, jobs, kind in ((155, "AI", "at the computer", AI, "digital"), (745, "Me", "at the bench", ME, "analog")):
        d.box(x, 90, 262, 60, name, place, kind=kind)
        for i, job in enumerate(jobs):
            y = 148 + i * 38
            d.box(x, y, 262, 30, "", kind=kind)
            d.text(x, y + 5, job, anchor="middle", bold=i == len(jobs) - 1 and kind == "analog")
    d.box(450, 186, 100, 76, "The box", kind="plain")
    for middle, label, kind in ((343, "USB, also\nthrough a mixer", "digital"), (557, "hands,\nears", "analog")):
        for end in (middle - 55, middle + 55):  # from the middle, so that both ends get an arrow
            d.wire((middle, 186), (end, 186), kind=kind, arrow=True)
        d.text(middle, 154, label, anchor="middle", color=SOFT)
    d.wire((165, 316), (165, 350), (735, 350), (735, 321), arrow=True)
    d.wire((775, 316), (775, 388), (125, 388), (125, 321), arrow=True)
    for y, label in ((350, "one request"), (388, "what I did, and what I heard")):
        d.parts.append(f'<rect x="{450 - 115}" y="{y - 14}" width="230" height="28" rx="14" fill="{PANEL}"/>')
        d.text(450, y + 5, label, anchor="middle", bold=True)
    return d
