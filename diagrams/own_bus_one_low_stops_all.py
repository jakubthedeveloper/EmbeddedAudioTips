"""One I2C wire: a resistor pulls it up, every device can only pull it down. A drawing of the principle."""

from sketch import SOFT, Drawing

DEVICES = ("ESP32", "Knobs", "Codec")


def draw():
    d = Drawing(
        900, 452,
        "One wire, and everybody can pull it down",
        "The principle of one I2C wire, SDA, drawn twice. A resistor, for example 4.7 kilohms, connects the wire "
        "to 3.3 volts, never to 5 volts. Three devices sit on the wire: the ESP32, the knobs and the codec. Each has "
        "a switch to ground and can only pull the wire down. On the left everybody lets go when it is not their turn, "
        "so the wire goes up and down and carries data. On the right the switch of the knobs stays closed. "
        "The wire stays at 0 volts, and nobody else on it can talk. The second wire, SCL, works the same way.",
    )
    _side(d, 0, "Everybody lets go in time", None)
    d.wire((450, 60), (450, 412), kind="digital")
    _side(d, 450, "The knobs don't let go", 1)
    d.text(24, 436, "Principle, 4.7 k is an example. The second wire, SCL, works the same way.", size=14, color=SOFT)
    return d


def _side(d, shift, title, stuck):
    d.text(shift + 30, 72, title, size=16, bold=True)
    wire_y, ground_y = 168, 262
    stuck_kind = "plain" if stuck is None else "analog"
    d.text(shift + 76, 98, "3.3 V, never 5 V", size=14)
    d.resistor((shift + 60, 92), (shift + 60, wire_y), "4.7 k")
    d.wire((shift + 60, wire_y), (shift + 410, wire_y), kind=stuck_kind)
    d.text(shift + 410, wire_y - 10, "SDA", size=14, anchor="end", bold=True)
    for number, name in enumerate(DEVICES):
        x = shift + 150 + number * 105
        closed = number == stuck
        kind = "analog" if closed else "plain"
        d.dot(x, wire_y, kind=stuck_kind)
        d.wire((x, wire_y), (x, wire_y + 30), kind=kind)
        d.wire((x, wire_y + 30), (x if closed else x + 20, wire_y + 62), kind=kind)
        d.wire((x, wire_y + 66), (x, ground_y), kind=kind)
        if closed:
            d.wire((x, wire_y + 60), (x, wire_y + 68), kind=kind)
        d.ground(x, ground_y)
        d.text(x, ground_y + 42, name, size=14, anchor="middle", bold=closed)

    top, bottom = 336, 380
    d.text(shift + 52, top + 5, "3.3 V", size=14, anchor="end", color=SOFT)
    d.text(shift + 52, bottom + 5, "0 V", size=14, anchor="end", color=SOFT)
    left = shift + 66
    if stuck is None:
        points, level = [(left, top)], top
        for step in (30, 24, 24, 48, 24, 24, 24, 48, 24, 24):
            x = points[-1][0] + step
            points.append((x, level))
            level = bottom if level == top else top
            points.append((x, level))
        points.append((shift + 410, level))
        d.wire(*points, kind="plain")
        d.text(shift + 66, 404, "the wire carries data", size=14)
    else:
        d.wire((left, top), (left + 40, top), (left + 40, bottom), (shift + 410, bottom), kind="analog")
        d.text(shift + 66, 404, "stuck at 0 V: nobody else can talk", size=14)
