"""The power path of Samplotron and its two separate grounds, from its docs/documentation.md."""

from sketch import PAPER, SOFT, Drawing

ROW, RAIL = 150, 250


def draw():
    d = Drawing(
        900, 350,
        "The power path has two grounds that never touch",
        "The power goes from a 9 volt socket to a step-down converter set to 5 volts, then to an "
        "isolator and to the BAT connector of the ESP32 board. The socket, the step-down and the input "
        "of the isolator share the supply ground. The output of the isolator, the board and the sleeve "
        "of the output jack share the sampler ground. No wire joins the two grounds.",
    )
    _area(d, 24, 416)
    _area(d, 464, 876)
    d.text(40, 88, "supply side", size=15, bold=True)
    d.text(860, 88, "sampler side", size=15, anchor="end", bold=True)

    for start, end in ((135, 185), (315, 370), (510, 570)):
        d.wire((start, ROW), (end, ROW), kind="power", arrow=True)
    d.wire((710, ROW), (755, ROW), kind="analog", arrow=True)

    d.wire((85, ROW), (85, RAIL), (395, RAIL), (395, ROW))
    d.wire((250, ROW), (250, RAIL))
    d.dot(250, RAIL)
    d.wire((485, ROW), (485, RAIL), (810, RAIL), (810, ROW))
    d.wire((640, ROW), (640, RAIL))
    d.dot(640, RAIL)

    d.box(85, ROW, 100, 60, "9 V", "socket")
    d.box(250, ROW, 130, 60, "Step-down", "9 V to 5 V")
    d.box(440, ROW, 140, 60, "Isolator", "5 V to 5 V", kind="digital")
    d.box(640, ROW, 140, 60, "ESP32 board", "BAT connector")
    d.box(810, ROW, 110, 60, "Output", "jack")

    d.text(240, RAIL + 26, "supply ground", size=15, anchor="middle")
    d.text(650, RAIL + 26, "sampler ground", size=15, anchor="middle")
    d.text(440, 326, "No wire may cross this gap.", size=15, anchor="middle", bold=True)
    return d


def _area(d, left, right):
    d.parts.append(
        f'<rect x="{left}" y="64" width="{right - left}" height="230" rx="10" fill="#f1e9d6"/>'
    )
