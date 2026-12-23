"""How far the pitch of an ESP32 LED timer is from the note, for every key of a piano. Calculated.

Same formula as main/pitch.h of the synthesizer: 80 MHz, a counter of 12 bits, a divider in steps of 1/256.
"""

import math

from sketch import FILLS, KINDS, SOFT, Drawing

CLOCK, COUNT = 80_000_000, 4096
KEYS = range(21, 109)  # A0 to C8
DETUNE = 7


def note(key):
    return 440 * 2 ** ((key - 69) / 12)


def played(hertz):
    """What comes out: the divider can only be a whole number of 1/256."""
    return CLOCK * 256 / (round(CLOCK * 256 / (hertz * COUNT)) * COUNT)


def cents(hertz, target):
    return abs(1200 * math.log2(hertz / target))


WHOLE = {key: cents(played(round(note(key))), note(key)) for key in KEYS}
FINE = {key: cents(played(note(key)), note(key)) for key in KEYS}


def draw():
    d = Drawing(
        900, 470,
        "How far each key of a piano would be out of tune",
        f"Bars for the 88 keys of a piano, in cents, hundredths of a semitone. Gray: the pitch is rounded to the "
        f"nearest whole hertz. The lowest key, A0, is {WHOLE[21]:.0f} cents off, C1 {WHOLE[24]:.0f} and E2 {WHOLE[40]:.0f}, and above C sharp 3 no "
        f"key is more than 5 cents off. Keys such as A1 with exactly 55 hertz are right. Blue: the divider is set "
        f"directly. No key is more than {max(FINE.values()):.1f} cents off, so the blue line stays at the bottom. A dotted line marks "
        f"{DETUNE} cents, the distance I put between my two oscillators on purpose. Sharp or flat is not shown. Calculated.",
    )
    c = d.chart(70, 98, 870, 370, (20, 109), (0, 35))
    c.y_axis({0: "0", 10: "10", 20: "20", 30: "30"}, "cents off, a hundredth of a semitone each")
    y = c.y(DETUNE)
    for key, value in WHOLE.items():
        x, top = c.x(key), c.y(value)
        d.parts.append(f'<rect x="{x - 3.2:.1f}" y="{top:.1f}" width="6.4" height="{c.bottom - top:.1f}" '
                       f'fill="{FILLS["digital"]}" stroke="{KINDS["digital"][0]}" stroke-width="1"/>')
    d.wire((c.left, y), (c.right, y), kind="power")
    d.text(c.right, y - 9, f"{DETUNE} cents: how far apart I set my two oscillators on purpose", anchor="end")
    line = " ".join(f"{c.x(key):.1f},{c.y(value):.1f}" for key, value in FINE.items())
    d.parts.append(f'<polyline points="{line}" fill="none" stroke="{KINDS["analog"][0]}" stroke-width="3.5"/>')
    c.x_axis({21: "A0", 28: "E1", 40: "E2", 52: "E3", 64: "E4", 76: "E5", 88: "E6", 100: "E7", 108: "C8"})
    d.text(c.x(21) + 10, c.y(WHOLE[21]) + 3, f"A0: {WHOLE[21]:.0f}")
    d.text(c.x(40), c.y(WHOLE[40]) - 34, f"E2, the low string of a guitar: {WHOLE[40]:.1f}")
    d.wire((c.x(40), c.y(WHOLE[40]) - 28), (c.x(40), c.y(WHOLE[40]) - 3), arrow=True)

    d.parts.append(f'<rect x="70" y="416" width="16" height="16" fill="{FILLS["digital"]}" stroke="{KINDS["digital"][0]}"/>')
    d.text(96, 429, "rounded to the nearest whole hertz")
    d.wire((400, 424), (434, 424), kind="analog")
    d.text(444, 429, f"divider set directly: never more than {max(FINE.values()):.1f}")
    d.text(70, 455, "Calculated for the classic ESP32, 80 MHz and a counter of 4096. Sharp or flat is not shown.", color=SOFT)
    return d
