"""Where the rounding begins, on a ruler in dB below full scale.

DubVoxBox lib/fx_core/src/fx_config.h: EXACT_ZERO_BELOW = 1e-15 (-300 dBFS). The others are calculated: one step of
16 bits is 1/32768 (-90 dB), the smallest normal float 1.18e-38 (-759 dB), the smallest float 1.4e-45 (-897 dB).
"""

from sketch import FILLS, INK, KINDS, PANEL, SILVER, SOFT, Drawing

LEFT, RIGHT, LOWEST = 50, 850, 900


def x(db):
    return LEFT + db / LOWEST * (RIGHT - LEFT)


def draw():
    d = Drawing(
        900, 330,
        "Far below the music, far above the trouble",
        "A ruler of loudness, from 0 dB, the loudest sound, down to minus 897 dB. The smallest step of 16-bit sound is "
        "at minus 90 dB. Everything below minus 300 dB (1e-15) is rounded to zero. The denormals that "
        "cause the trouble begin only at minus 759 dB (1.2e-38), and the ruler ends with the last one "
        "at minus 897 dB (1.4e-45). Calculated.",
    )
    d.text(24, 60, "Levels below the loudest sound. Calculated.", color=SOFT)
    top, bottom = 150, 200
    for start, end, fill in ((0, 90, FILLS["analog"]), (90, 300, PANEL), (300, 759, SILVER), (759, 897, FILLS["digital"])):
        d.parts.append(f'<rect x="{x(start):g}" y="{top}" width="{x(end) - x(start):g}" height="{bottom - top}" '
                       f'fill="{fill}" stroke="{INK}" stroke-width="1.5"/>')
    d.text(x(45), 180, "music", anchor="middle", bold=True)
    d.text(x(195), 180, "kept, not heard", anchor="middle")
    d.text(x(530), 180, "rounded to zero", anchor="middle", bold=True)
    d.text(x(828), 180, "denormals", anchor="middle", bold=True)
    for db, label in ((0, "0 dB"), (90, "−90 dB"), (300, "−300 dB"), (759, "−759 dB"), (897, "−897 dB")):
        d.wire((x(db), bottom), (x(db), bottom + 12))
        d.text(x(db), bottom + 30, label, anchor="middle", bold=True)
    d.text(x(90), bottom + 50, "smallest step\nof 16 bits", anchor="middle", color=SOFT)
    d.text(x(300), bottom + 50, "1e-15", anchor="middle", color=SOFT)
    d.text(x(759), bottom + 50, "1.2e-38", anchor="middle", color=SOFT)
    d.text(x(897), bottom + 50, "1.4e-45", anchor="middle", color=SOFT)
    d.wire((x(300), 108), (x(300), top - 2), kind="analog", arrow=True)
    d.text(x(300) + 10, 116, "my limit: everything to the right becomes 0", bold=True, color=KINDS["analog"][0])
    d.text(24, 306, "The rounding removes the denormals, and everything close enough to become one of them soon.", color=SOFT)
    return d
