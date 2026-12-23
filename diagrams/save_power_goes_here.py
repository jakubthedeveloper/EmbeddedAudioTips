"""What is left on the card if the power goes at each step of a save.

Samplotron: saveToSd() and loadFromSd() in src/settings_store.cpp, and the version before 0f88fc7 for the first row.
Checked by running that code on a computer with a simulated card and stopping it before every change on the card.
A simulated card makes each change completely or not at all, a real one can also fail inside a change.
"""

from sketch import FILLS, INK, KINDS, PANEL, RULE, SOFT, TINTS, Drawing

COLUMNS = (300, 442, 584)
ROWS = (
    ("Writing the new file", ("old", "older", "a part"), 0, "the old preset"),
    ("New file checked", ("old", "older", "new"), 0, "the old preset"),
    ("Older backup deleted", ("old", "", "new"), 0, "the old preset"),
    ("Old preset is now the backup", ("", "old", "new"), None, "empty keys"),
    ("New file is now the preset", ("new", "old", ""), 0, "the new preset"),
)


def row(d, y, name, files, used, start):
    d.text(40, y + 28, name, size=15, bold=True)
    for number, (x, state) in enumerate(zip(COLUMNS, files)):
        chosen = number == used
        kind = "analog" if chosen else "digital"
        fill = FILLS["analog"] if chosen else (TINTS["digital"] if state else "none")
        dash = "" if chosen else f' stroke-dasharray="{KINDS["digital"][1]}"'
        d.parts.append(
            f'<rect x="{x}" y="{y + 4}" width="128" height="38" rx="5" fill="{fill}" '
            f'stroke="{KINDS[kind][0]}" stroke-width="2"{dash}/>'
        )
        d.text(x + 64, y + 28, state or "no file", size=15, anchor="middle", bold=chosen, color=INK if state else SOFT)
    d.text(732, y + 28, start, size=15, bold=used is None)


def draw():
    d = Drawing(
        900, 510,
        "The power goes in the middle of a save. What is left?",
        "A table with the three files on the card, the preset, its backup and the new file, after each step, and what the sampler "
        "starts with if the power goes there. The first way, deleting the preset and writing it again: the preset is only a part, there are no other files, "
        "and the box starts with empty keys. The way it is now. While the new file is written: preset old, backup older, new "
        "file a part, it starts with the old preset. New file checked: old, older, new, it starts with the old preset. Older "
        "backup deleted: old, no backup, new, still the old preset. Old preset renamed to backup: no preset, backup old, new file "
        "complete, and the box starts with empty keys, but both good files are on the card, so don't save now. New file renamed to preset: preset new, backup old, "
        "it starts with the new one. Checked with the code of the sampler and a simulated card on a computer.",
    )
    for x, head in zip(COLUMNS, ("preset", "backup", "new file")):
        d.text(x + 64, 74, head, size=15, anchor="middle", bold=True)
    d.text(732, 74, "It starts with", size=15, bold=True)
    d.text(24, 74, "Delete, then write again", size=15, color=SOFT)
    d.parts.append(f'<rect x="24" y="86" width="852" height="52" rx="8" fill="{PANEL}" stroke="{RULE}"/>')
    row(d, 89, "Writing the preset", ("a part", "", ""), None, "empty keys")
    d.text(24, 172, "The way it is now, step by step", size=15, color=SOFT)
    d.parts.append(f'<rect x="24" y="184" width="852" height="262" rx="8" fill="{PANEL}" stroke="{RULE}"/>')
    for number, values in enumerate(ROWS):
        if number == 3:
            d.parts.append(f'<rect x="28" y="{190 + number * 50}" width="844" height="48" rx="6" fill="{TINTS["power"]}"/>')
        row(d, 191 + number * 50, *values)
    d.text(24, 474, "Blue: the file it starts with. In the darker row there is none. Both good files are on the card, so don't save now.")
    d.text(24, 496, "Checked with the sampler's own code and a simulated card, on a computer.", color=SOFT)
    return d
