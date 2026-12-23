"""The steps of a save in the sampler and the codes that belong to them.

Samplotron: docs/save-errors.md, include/save_diagnostics.h, src/sampler_save_service.cpp, src/settings_store.cpp.
"""

from sketch import GLOW, INK, SOFT, Drawing

STEPS = (
    ("1. Stop the sound", "E03", "E03: a sound\ndoesn't stop"),
    ("2. Load the samples", "E04, E05", "E05: they could\nnot be prepared"),
    ("3. Build the text", "E06, E07", "E06: not enough\nfree memory"),
    ("4. Write a new file", "E08 to E10", "E10: the card took\nonly a part"),
    ("5. Read it back", "E11 to E15", "E15: it differs from\nwhat was sent"),
    ("6. Swap the files", "E16, E17", "E17: the new file\ncan't take its place"),
)


def draw():
    d = Drawing(
        900, 470,
        "Each code belongs to one step of the save",
        "A chain of six steps with the codes for each. 1, stop the sound: E03, for example a sound doesn't stop. 2, load the samples "
        "for the new setup: E04 and E05, for example they could not be prepared. 3, build the text of the preset in memory: E06 and "
        "E07, for example not enough free memory. 4, write a new file: E08 to E10, for example E10, the card took only a part. 5, read "
        "it back and compare: E11 to E15, for example E15, it differs from what was sent. 6, swap the files: E16 and E17, for example "
        "E17, the new file can't take the place of the old one. The old preset is not touched before step 6. "
        "E00 is an unknown failure. E01 and E02 mean that the save didn't start.",
    )
    d.parts.append(f'<rect x="24" y="246" width="566" height="160" rx="10" fill="{GLOW}" opacity="0.55"/>')
    for number, (name, codes, example) in enumerate(STEPS):
        column, row = number % 3, number // 3
        x, y = 150 + column * 300, 104 + row * 186
        d.box(x, y, 226, 66, name, codes, kind="analog" if number in (3, 4) else "digital")
        d.text(x - 104, y + 58, example, color=INK)
        if column < 2:
            d.wire((x + 115, y), (x + 184, y), arrow=True)
    d.wire((846, 139), (846, 214), (150, 214), (150, 255), arrow=True)
    d.text(40, 394, "The card is written here, but only to a new file. The old preset is not touched.", bold=True)
    d.text(24, 434, "One example for each step. The code tells you where the save stopped, not why.", color=INK)
    d.text(24, 456, "E00: unknown failure. E01 and E02: the save didn't start.", color=SOFT)
    return d
