"""How a metal jack joins ground to a metal box, and how insulating washers prevent it."""

from sketch import FILLS, INK, KINDS, SILVER, SOFT, Drawing

GROUND = FILLS["analog"]
APART = SILVER
PLASTIC = KINDS["power"][0]


def draw():
    d = Drawing(
        900, 425,
        "A nut can join ground to the box",
        "Two side views of an output jack in the wall of a metal box. In the first the metal "
        "thread and the nut touch the wall, so the whole box is connected to ground. In the "
        "second an insulating washer on each side, one with a collar inside the hole, keeps the "
        "metal of the jack away from the wall, and the box is not connected. Only for a "
        "low-voltage box with a separate adapter.",
    )
    _jack(d, 0, "Metal on metal", insulated=False)
    d.wire((450, 60), (450, 345))
    _jack(d, 450, "With insulating washers", insulated=True)

    x = 30
    for fill, name, step in ((GROUND, "connected to ground", 200), (APART, "not connected", 155), (PLASTIC, "plastic, does not conduct", 0)):
        _bar(d, x, 366, 26, 16, fill)
        d.text(x + 34, 379, name, size=14, color=SOFT)
        x += step
    d.text(30, 408, "Only for a low-voltage box with a separate adapter.", size=14, bold=True)
    return d


def _jack(d, shift, title, insulated):
    d.text(30 + shift, 74, title, size=16, bold=True)
    wall, middle = 225 + shift, 205
    fill = APART if insulated else GROUND
    hole = 28 if insulated else 20
    _bar(d, wall, 95, 16, middle - hole - 95, fill)
    _bar(d, wall, middle + hole, 16, 315 - middle - hole, fill)
    left, right = (wall - 12, wall + 28) if insulated else (wall, wall + 16)
    _bar(d, left - 110, middle - 45, 110, 90, GROUND)
    d.text(left - 55, middle - 2, "output\njack", size=15, anchor="middle", bold=True)
    thread = 20
    _bar(d, left, middle - thread, right - left + 62, 2 * thread, GROUND)
    _bar(d, right, middle - 38, 24, 76, GROUND)
    d.text(right + 28, middle + 42, "nut", size=14)
    if insulated:
        for top, collar in ((middle - 44, middle - 27), (middle + 20, middle + 20)):
            _bar(d, wall - 11, top, 10, 24, PLASTIC)
            _bar(d, wall + 17, top, 10, 24, PLASTIC)
            _bar(d, wall - 2, collar, 20, 7, PLASTIC)
    d.wire((left - 150, middle), (left - 110, middle))
    d.text(left - 150, middle - 10, "ground", size=14, anchor="middle")
    d.text(wall + 28, 112, "wall of the box", size=14)
    d.text(wall + 28, 306, "box is not on ground" if insulated else "box is on ground", size=15, bold=True)


def _bar(d, x, y, width, height, fill):
    d.parts.append(
        f'<rect x="{x}" y="{y}" width="{width}" height="{height}" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>'
    )
