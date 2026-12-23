"""How to read two recordings of one tone, as in tip 09. The bars are examples."""

from sketch import FILLS, KINDS, SOFT, Drawing

LEFT = 250
LOUD, QUIET = 300, 90


def draw():
    d = Drawing(
        900, 320,
        "Two recordings, two answers",
        "Two results of recording one tone at the headphone socket and at the output jack. The socket is "
        "clearly louder: the level is lost between the two, so check the transformer if there is one, the "
        "knob, the jack, the wires and the solder joints. Both are about the same: the part between them is fine, so check the sample, the "
        "volume in the code, the chip settings, the cable and the mixer.",
    )
    rows = (
        (75, "The socket is\nclearly louder", LOUD, QUIET, "Lost between the two",
         "check the transformer if there is\none, the knob, the jack,\nthe wires and solder joints"),
        (185, "Both are about\nthe same", QUIET, QUIET, "Not lost between them",
         "check the sample, the volume\nin the code, the chip settings,\nthe cable and the mixer"),
    )
    for y, title, socket, jack, where, note in rows:
        d.text(24, y + 25, title, size=15, bold=True)
        for lane, name, length, kind in ((y + 7, "socket", socket, "digital"), (y + 43, "jack", jack, "analog")):
            d.text(LEFT - 10, lane + 16, name, anchor="end", color=SOFT)
            d.parts.append(
                f'<rect x="{LEFT}" y="{lane}" width="{length}" height="22" rx="4" fill="{FILLS[kind]}" stroke="{KINDS[kind][0]}" stroke-width="1.5"/>'
            )
        d.text(620, y + 22, where, size=15, bold=True)
        d.text(620, y + 42, note, size=14, color=SOFT)
    d.text(24, 298, "The length of a bar is the recorded level. The lengths are examples.", size=14, color=SOFT)
    return d
