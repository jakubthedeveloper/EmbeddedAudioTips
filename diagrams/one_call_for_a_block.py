"""How Samplotron handed its sound to the I2S driver, before and after commit 30bb6ba. Calls a second are calculated."""

from sketch import FILLS, KINDS, SOFT, Drawing

SHOWN = 14


def cell(d, x, y, kind="analog", size=14):
    d.parts.append(
        f'<rect x="{x:g}" y="{y:g}" width="{size}" height="{size}" rx="2" fill="{FILLS[kind]}" '
        f'stroke="{KINDS[kind][0]}" stroke-width="1.2"/>'
    )


def draw():
    d = Drawing(
        900, 420,
        "The same 128 samples, 128 calls or one",
        "Two ways from the program to the queue of finished sound. Before: every sample goes over in a call of its own, "
        "44,100 calls a second. Now: the program collects 128 samples and hands them over in one call, about 345 calls "
        "a second. Calculated for 44,100 samples a second. The samples are the same in both.",
    )
    rows = (
        (150, "Before", "44,100 calls a second", "one sample in each call (14 of the 128 are drawn)"),
        (318, "Now", "about 345 calls a second", "128 samples in one call"),
    )
    for y, name, calls, note in rows:
        d.text(24, y - 62, name, size=17, bold=True)
        d.text(450, y - 64, calls, size=17, bold=True, anchor="middle")
        d.box(104, y, 160, 90, "My program", "mixes the sounds")
        d.box(796, y, 160, 90, "Queue", "waits for the\naudio chip", kind="digital")
        if name == "Before":
            for n in range(SHOWN):
                x = 196 + n * 37
                d.wire((x, y), (x + 34, y), arrow=True)
                cell(d, x + 5, y - 22)
        else:
            d.wire((186, y), (714, y), arrow=True)
            for n in range(32):
                for row in range(4):
                    cell(d, 258 + n * 12, y - 52 + 12 * row, size=11)
        d.text(450, y + 26, note, size=15, anchor="middle", color=SOFT)
    d.text(24, 402, "Calculated for 44,100 samples a second. The samples are the same in both.", color=SOFT)
    return d
