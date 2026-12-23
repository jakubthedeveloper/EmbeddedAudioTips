"""The versions of the echo that were compared by ear, and which one stayed.

DubVoxBox: tasks/T09c-tape-character.md ("Jakub's choice") and tasks/T10-delay-building-blocks.md
(the closing round, for the reading between samples).
"""

from sketch import SOFT, Drawing

ROWS = (
    ("The tape wavers", ("not at all", ""), ("a little", "0.35 % at most: stayed"), ("a lot", "1 % at most: too obvious"), 1),
    ("Tape hiss", ("none", "stayed"), ("on the way out", ""), ("inside the loop", "it builds up"), 0),
    ("Peaks rounded off", ("only the loud ones", ""), ("each one a little", "a cubic curve: stayed"), ("another round curve", "tanh"), 1),
    ("High tones cut above", ("6 kHz", ""), ("4.5 kHz", "stayed"), ("3.5 kHz", "too dark"), 1),
    ("Between two samples", ("a straight line", "stayed"), ("a smooth curve", "I heard no difference"), None, 0),
)


def draw():
    d = Drawing(
        900, 520,
        "What I listened to, and what stayed",
        "Five rows of versions, the one that stayed in blue with a solid frame. How much the tape wavers: not at all, a "
        "little (0.35 percent at most, stayed), a lot (1 percent at most, too obvious). Tape hiss: none (stayed), added on the "
        "way out, added inside the loop, where it builds up. Peaks rounded off: only the loud ones, each one a "
        "little with a cubic curve (stayed), another round curve called tanh. Where the high tones are cut inside the "
        "loop: above 6 kHz, above 4.5 kHz (stayed), above 3.5 kHz (too dark). How the gap between two samples is filled: a straight line "
        "(stayed), a smooth curve, where I heard no difference and the line takes less work.",
    )
    y = 100
    for name, *versions, chosen in ROWS:
        note_below = name == "Between two samples"
        d.text(24, y - 5 if note_below else y + 5, name, size=15, bold=True)
        if note_below:
            d.text(24, y + 15, "how the gap is filled", color=SOFT)
        for number, version in enumerate(versions):
            if version is None:
                continue
            label, note = version
            d.box(326 + number * 218, y, 204, 58, label, note, kind="analog" if number == chosen else "digital")
        y += 78
    d.text(24, 476, "Blue: the version in my box. Gray: the ones I didn't keep.")
    d.text(24, 501, "Sound files made on a computer with the echo program of the box, compared by ear.", color=SOFT)
    return d
