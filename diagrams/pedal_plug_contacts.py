"""The contacts of a three-contact and a two-contact plug, and where to measure an expression pedal.

General knowledge about 6.35 mm plugs, for the bench steps of tips/21-expression-pedal.md.
"""

from sketch import GLOW, INK, KINDS, SILVER, SOFT, TINTS, Drawing

# Left and right edge of every part of a plug. Both plugs lie at the same place in the jack.
SLEEVE, RING, TIP = (270, 480), (492, 552), (564, 690)


def part(d, edges, y, kind):
    left, right = edges
    d.parts.append(f'<rect x="{left}" y="{y - 20}" width="{right - left}" height="40" '
                   f'fill="{TINTS[kind]}" stroke="{KINDS[kind][0]}" stroke-width="2"/>')


def plug(d, y, ring):
    d.parts.append(f'<rect x="150" y="{y - 32}" width="120" height="64" rx="8" fill="{SILVER}" '
                   f'stroke="{INK}" stroke-width="2"/>')
    d.text(210, y + 5, "cable", anchor="middle", color=SOFT)
    # The dark core shows between the contacts as the insulating rings.
    d.parts.append(f'<rect x="272" y="{y - 17}" width="300" height="34" fill="{INK}"/>')
    part(d, SLEEVE if ring else (SLEEVE[0], RING[1]), y, "plain")
    if ring:
        part(d, RING, y, "digital")
    left, right = TIP
    d.parts.append(f'<path d="M{left},{y - 20}H{right - 40}L{right},{y - 7}V{y + 7}L{right - 40},{y + 20}H{left}Z" '
                   f'fill="{TINTS["analog"]}" stroke="{KINDS["analog"][0]}" stroke-width="2"/>')
    d.text(375 if ring else 411, y + 5, "sleeve", size=16, anchor="middle", bold=True)
    d.text(612, y + 5, "tip", size=16, anchor="middle", bold=True)


def draw():
    d = Drawing(
        900, 440,
        "Where to measure, and what a two-contact plug does to the ring",
        "Two plugs, one above the other. The upper one has three contacts: the tip at the end, a short ring, and the "
        "long sleeve next to the cable. The probes of the meter, set to resistance, go on the tip and the sleeve. The "
        "lower one has two contacts, tip and sleeve, and its sleeve also covers the place of the ring. In a jack with "
        "three contacts it joins the ring to the sleeve, which is ground. Measure the pedal while it is not connected "
        "to anything.",
    )
    top, bottom = 170, 300
    d.parts.append(f'<rect x="{RING[0] - 6}" y="{top - 44}" width="{RING[1] - RING[0] + 12}" '
                   f'height="{bottom - top + 80}" fill="{GLOW}" opacity="0.6"/>')
    plug(d, top, True)
    plug(d, bottom, False)
    d.text(522, top + 5, "ring", size=16, anchor="middle", bold=True)
    for x in (375, 612):
        d.wire((x, 104), (x, top - 22), arrow=True)
        d.text(x, 92, "probe", size=16, anchor="middle")
    d.text(24, top - 48, "Three contacts", size=16, bold=True)
    d.text(24, bottom - 48, "Two contacts", size=16, bold=True)
    d.text(522, bottom + 58, "the ring's place", anchor="middle", color=SOFT)
    d.text(24, 392, "In a jack with three contacts, a two-contact plug joins the ring to the sleeve, which is ground.", size=15, bold=True)
    d.text(24, 418, "Set the meter to resistance and measure the pedal while it is not connected to anything.", color=SOFT)
    return d
