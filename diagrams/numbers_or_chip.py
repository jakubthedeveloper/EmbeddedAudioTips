"""The bench test with 1 and 3 seconds of silence after a faded sound, as in tip 04."""

from sketch import KINDS, SOFT, Drawing

LEFT, SECOND = 215, 75
SOUND = 1.6  # seconds, only for the drawing


def draw():
    d = Drawing(
        900, 460,
        "When does it pop? The answer shows where to look",
        "Three results of one test, each with 1 second and 3 seconds of silence after a faded sound. No "
        "pop: the edge of the sound was the problem. A pop at the end of the file, later with the longer "
        "silence: the way the program ends a sound. A pop at the same moment in both: the chip.",
    )
    rows = (
        (75, "No pop", None, "The edge of the sound", "add a short fade in your code"),
        (195, "Pop at the end\nof the file", "end", "How your program\nends a sound", ""),
        (315, "Pop at the same\nmoment in both", 0.6, "The chip", "and its mute settings"),
    )
    for y, title, pop, where, note in rows:
        d.text(24, y + 34, title, size=15, bold=True)
        for lane, silence in ((y + 22, 1), (y + 66, 3)):
            start = LEFT + SOUND * SECOND
            end = start + silence * SECOND
            d.box((LEFT + start) / 2, lane, start - LEFT, 32, "sound", kind="digital")
            d.box((start + end) / 2, lane, end - start, 32, "" if pop == 0.6 else f"{silence} s", kind="plain")
            if pop:
                x = end if pop == "end" else start + pop * SECOND
                d.parts.append(f'<circle cx="{x:g}" cy="{lane:g}" r="9" fill="{KINDS["analog"][0]}"/>')
        d.text(620, y + 34, where, size=15, bold=True)
        d.text(620, y + 54, note, size=14, color=SOFT)
    d.parts.append(f'<circle cx="33" cy="432" r="9" fill="{KINDS["analog"][0]}"/>')
    d.text(50, 437, "the pop", size=14)
    d.text(LEFT, 437, "after the sound: pure silence, 1 s or 3 s. In the last row the place of the pop is an example.", size=14, color=SOFT)
    return d
