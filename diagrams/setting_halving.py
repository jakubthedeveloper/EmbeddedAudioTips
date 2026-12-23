"""Finding one bad setting among sixteen changed ones by halving. A made-up example, except that the last line is the
test done on Samplotron: only the suspect goes back, everything else keeps its new value."""

from sketch import FILLS, KINDS, PANEL, SOFT, Drawing

BAD = 11
ROWS = (
    ("Before", (), "quiet", "one of the 16 changes"),
    ("All new", range(1, 17), "noise", "1 to 16"),
    ("Test 1", range(1, 9), "quiet", "9 to 16"),
    ("Test 2", range(9, 13), "noise", "9 to 12"),
    ("Test 3", range(9, 11), "quiet", "11 or 12"),
    ("Test 4", (11,), "noise", "it is 11"),
    ("Proof", [n for n in range(1, 17) if n != BAD], "quiet", "11 alone"),
)


def square(d, x, y, new):
    """A setting: filled with its new value, empty with its old one."""
    kind = "analog" if new else "digital"
    fill = FILLS[kind] if new else PANEL
    d.parts.append(
        f'<rect x="{x - 12}" y="{y - 14}" width="24" height="28" rx="5" fill="{fill}" '
        f'stroke="{KINDS[kind][0]}" stroke-width="2"/>'
    )


def draw():
    d = Drawing(
        900, 494,
        "Sixteen changed settings, one of them is noisy",
        "A made-up example of finding one bad setting among sixteen changed ones. Before: all 16 have their old "
        "value, quiet. All new: all 16 have their new value, and there is noise. Test 1: only 1 to 8 are new, quiet, so it is one of 9 to 16. Test 2: only 9 to 12 are new, "
        "noise, so it is one of these. Test 3: only 9 and 10 are new, quiet, so it is 11 or 12. Test 4: only 11 is new, "
        "noise, so it is 11. Proof: all are new and only 11 is old, quiet, so it is 11 alone. Before every start: "
        "mixer down, headphones off your ears.",
    )
    d.text(650, 72, "you hear", color=SOFT, anchor="middle")
    d.text(738, 72, "suspects", color=SOFT)
    for number in range(1, 17):
        d.text(110 + (number - 1) * 31, 72, str(number), anchor="middle", color=SOFT)
    for index, (name, new, heard, suspects) in enumerate(ROWS):
        y = 104 + index * 46
        d.text(24, y + 5, name, bold=True)
        for number in range(1, 17):
            square(d, 110 + (number - 1) * 31, y, number in new)
        d.text(650, y + 5, heard, anchor="middle", bold=heard == "noise")
        d.text(738, y + 5, suspects)
    square(d, 36, 436, True)
    d.text(58, 441, "new value")
    square(d, 166, 436, False)
    d.text(188, 441, "old value, the one that worked")
    d.text(24, 476, "A made-up example. Before every start: mixer down, headphones off your ears.", bold=True)
    return d
